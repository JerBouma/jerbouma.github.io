---
title: "Nokia's Smartphone Decline: Prices Fell Before Volume"
date: 2027-08-10 15:00:00 +0200
last_modified_at: 2027-08-10
permalink: /articles/nokia-decline-smartphones
excerpt: "Nokia sold 453 million phones in 2010, more than in 2007, for 25% less per phone. The profit of its phone division had already halved by then, before the volumes gave way."
description: "Nokia's decline in smartphones in numbers: from 2007 to 2010 it sold 4% more phones at 25% lower prices and lost half its phone profit. Then volumes went too."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Nokia led the world in phones for more than a decade, and its unit sales hardly showed that anything was wrong. The average price of those phones did, years earlier."
key_points:
  - "Between 2007 and 2010 Nokia sold 4% more phones, at an average price that fell 25%, from €86 to €64, and the operating profit of its phone division went from €7.6 billion to €3.5 billion."
  - "In 2010 Nokia sold a record 100 million smartphones, 48% more than a year earlier, for 21% less per phone. Two years later it sold 35 million."
  - "Nokia bought back €18.6 billion of its own shares from 2003 to 2008, almost five times the €3.8 billion Microsoft agreed to pay for the phone business in September 2013."
cover:
  image: /assets/images/articles/nokia-decline-smartphones/cover.jpg
  alt: "A large curved office building of glass and steel on the waterfront in Espoo, Finland, with buoys in the water in front of it under a clear sky."
  credit: "Nokia's former headquarters in Keilaniemi, Espoo, cropped from a photo by -Majestic-, August 2003, CC BY-SA 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Nokia_HQ.jpg"
  position: "50% 45%"
  creator: "-Majestic-"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

Nokia sold 453 million phones in 2010. That was 16 million more than in 2007, the year the first iPhone went on sale, and about one in every three phones sold in the world.

The decline was in the price. The average Nokia phone brought in €86 in 2007 and €64 in 2010, and over those three years the operating profit of the phone division fell by more than half, from €7.6 billion to €3.5 billion. Apart from a dip in the recession of 2009, the volumes only gave way in 2011 and 2012. For anyone who follows a market leader this matters, because unit sales and market share are the numbers companies like to report, and here they were the last to move. I use the phone division's figures in Nokia's annual reports from 2006 to 2013, next to its share price and its yearly statements.

## Most of the Share Price Was Gone Before the Memo

The moment people remember is February 2011. A memo by Stephen Elop, who had become chief executive in September 2010, leaked to the press on 8 February. It compared Nokia to a man standing on a burning oil platform. Three days later the company announced that its smartphones would run on Microsoft's Windows Phone, and the shares fell 14% that day. Nokia and the Euro Stoxx 50, both set to 100 on 7 November 2007, with most of the fall on the left side of the chart:

{% capture code_price %}
```python
# pip install financetoolkit numpy
import numpy as np
from financetoolkit import Toolkit

toolkit = Toolkit(["NOKIA.HE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", benchmark_ticker="^STOXX50E", convert_currency=False, enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# both set to 100 on 7 November 2007, Nokia's highest close after 2001
rebased = prices / prices.loc["2007-11-07"] * 100
to_2014 = rebased.loc[:"2014-04-25"]
latest = rebased.iloc[-1]
nokia = prices["NOKIA.HE"]
daily_change = nokia.pct_change().loc[["2011-02-11", "2013-09-03"]]

# the part of the fall that came before the announcement of 11 February 2011
before = (nokia["2007-11-07"] - nokia["2011-02-10"]) / (nokia["2007-11-07"] - nokia["2012-07-18"])

# earnings per share, without the one-off gain of 1,879 million euros in 2007
income = toolkit.get_income_statement().T
income.index = income.index.astype(str)
shares = income["Weighted Average Shares Diluted"]
earnings_2007 = (income["Net Income"]["2007"] - 1.879e9) / shares["2007"]
earnings_2010 = income["Net Income"]["2010"] / shares["2010"]
ratio_2007 = nokia["2007-12-28"] / earnings_2007
ratio_2010 = nokia["2010-12-30"] / earnings_2010
revenue_2025 = income["Revenue"]["2025"] / 1e9
part_from_earnings = np.log(earnings_2010 / earnings_2007) / np.log(nokia["2010-12-30"] / nokia["2007-12-28"])
```
{% endcapture %}
{% include ft-chart.html id="nok-price" src="/assets/data/article-charts.json" label="Share price of Nokia and the Euro Stoxx 50, closing prices with 7 November 2007 set to 100, weekly from January 2007 to April 2014, daily for 2011 and weekly from 2007 to December 2025" code=code_price mcp="What were the closing prices of Nokia in Helsinki (NOKIA.HE) on 7 November 2007, 10 February 2011, 11 February 2011, 18 July 2012, 2 September 2013, 3 September 2013 and 30 December 2025, where did the Euro Stoxx 50 (^STOXX50E) close on 7 November 2007 and 30 December 2025, and what were Nokia's net income and diluted weighted average shares in 2007 and 2010 and its revenue in 2025?" %}

**On the day before the announcement the shares stood at €8.16, against €28.42 in November 2007, so 75% of the fall to the low of €1.37 in July 2012 had already happened.** The financial crisis was part of that, but the Euro Stoxx 50 was down 31% and Nokia 71%.

Investors were also not paying a lower multiple for the same profit, which is what happened to [Netflix in 2022](/articles/netflix-subscriber-loss-2022). Without a one-off gain of €1.9 billion in 2007, Nokia's earnings per share went from €1.35 in 2007 to €0.50 in 2010, and its price-to-earnings ratio from about 20 to 16. Lower earnings explain around 80% of the fall in the share price between the end of those two years.

The shares did not recover after the phone business was sold. In December 2025 they closed at €5.57, which before dividends is 80% below November 2007, while the Euro Stoxx 50 stood 32% above its level of that day. By then Nokia mainly made network equipment, with net sales of €19.9 billion in 2025.

## Nokia Sold More Phones for Less Money

The earnings went down while the factories were busy. Nokia's phones per year, with the average price in the second tab:

{% capture code_units %}
```python
# pip install numpy pandas
import numpy as np
import pandas as pd

# Nokia's phone division (Devices & Services), annual reports for 2006 to 2012
phones = pd.DataFrame(
    {"sales": [33684, 37705, 35099, 27853, 29134, 23943, 15686], "units": [347.5, 437.1, 468.4, 431.8, 452.9, 417.1, 335.6]},
    index=range(2006, 2013),
)

# net sales in millions of euros divided by millions of phones
phones["price"] = phones["sales"] / phones["units"]

change_to_2010 = phones.loc[2010] / phones.loc[2007] - 1
change_to_2012 = phones.loc[2012] / phones.loc[2010] - 1

# the part of the lower sales after 2010 that came from the price, in logarithms
part_from_price = np.log(phones.loc[2012, "price"] / phones.loc[2010, "price"]) / np.log(phones.loc[2012, "sales"] / phones.loc[2010, "sales"])
```
{% endcapture %}
{% include ft-chart.html id="nok-units" src="/assets/data/article-charts.json" label="Phones sold by Nokia in millions per year and the average price per phone in euros, 2006 to 2012" code=code_units mcp="What were Nokia's (NOKIA.HE) revenue, gross margin and operating margin in each year from 2006 to 2012, in euros?" %}

**From 2007 to 2010 Nokia sold 4% more phones and received 25% less for each of them.** Sales of the division fell 23%, from €37.7 billion to €29.1 billion, and all of that came from the price.

A lower average price isn't bad news by itself. Nokia sold hundreds of millions of simple phones in Asia and Africa, and the average had been going down since before 2007 as these markets grew. In 2007 it fell 11%, and the profit still rose by 56%, because the phones cost less to make as well. After that the costs no longer kept up. The gross margin went from 36.5% in 2007 to 29.9% in 2010, and the more expensive phones were increasingly made by others.

## The Record Smartphone Year Was a Warning

The top of the range was the smartphone, and Nokia wasn't late to it. It estimated its own share of that market at about half in 2007. The number of smartphones sold by Nokia and by Apple, with the lines crossing between 2011 and 2012:

{% capture code_smartphones %}
```python
# pip install pandas
import pandas as pd

# millions of smartphones, annual reports of Nokia (calendar years) and Apple (years to September)
smartphones = pd.DataFrame(
    {"Nokia": [60.6, 67.8, 100.3, 77.3, 35.1], "iPhone": [11.627, 20.731, 39.989, 72.293, 125.046]},
    index=range(2008, 2013),
)
growth = smartphones.pct_change()

# net sales per smartphone in euros, from sales in millions of euros
price_2009 = 12676 / 67.8
price_2010 = 14786 / 100.3
price_change = price_2010 / price_2009 - 1
```
{% endcapture %}
{% include ft-chart.html id="nok-smartphones" src="/assets/data/article-charts.json" label="Smartphones sold by Nokia and Apple in millions per year, 2008 to 2012" code=code_smartphones mcp="What were Apple's (AAPL) revenue, gross margin and operating income in each fiscal year from 2008 to 2012?" %}

In 2010 Nokia sold 100 million smartphones, 48% more than the year before and two and a half times as many as Apple. On that chart alone it was winning. But **the average price of a Nokia smartphone fell 21% in that same year, from €187 to €147**, so 48% more phones brought in 17% more money.

The memo had the other half of this picture. Of all phones above $300, it said, Apple had a share of 25% in 2008 and 61% in 2010. Nokia's share of the whole smartphone market had slipped to 36% by then. The company was growing in the cheaper part of a market that itself grew 63% in a year, and Android phones were about to arrive in that part too.

After the choice for Windows Phone it went quickly. Nokia expected to sell about 150 million more phones on Symbian, the system it was leaving. Buyers and operators had less patience for a product whose end had been announced, and in 2011 and 2012 together all Nokia smartphones, including the new ones, came to 112 million. Whether another choice would have ended better can't be read from these numbers.

## Two Years Took Almost Half the Sales and All the Profit

From 2011 the volumes joined the price on the way down. Sales, profit and margin of the phone division, with the profit at its highest in 2007 and gone by 2012:

{% capture code_division %}
```python
# pip install pandas
import pandas as pd

# Nokia's phone division in millions of euros, annual reports for 2006 to 2013
division = pd.DataFrame(
    {
        "Net sales": [33684, 37705, 35099, 27853, 29134, 23943, 15686, 10735],
        "Operating profit": [4865, 7584, 5816, 3314, 3540, 884, -1100, -590],
    },
    index=range(2006, 2014),
)
division["Operating margin"] = division["Operating profit"] / division["Net sales"]
change = division.loc[2012, "Net sales"] / division.loc[2010, "Net sales"] - 1
```
{% endcapture %}
{% include ft-chart.html id="nok-division" src="/assets/data/article-charts.json" label="Net sales and operating profit of Nokia's phone division in billions of euros and its operating margin, per year, 2006 to 2013" code=code_division mcp="What were Nokia's (NOKIA.HE) revenue, operating income and net income in each year from 2006 to 2012, in euros?" %}

**Between 2010 and 2012 sales fell 46%, and a profit of €3.5 billion became a loss of €1.1 billion.** This time the number of phones (down 26%) and the price per phone (down 27%) each did about half of the work. China was hit hardest, where Nokia sold 83 million phones in 2010 and 28 million in 2012.

Phones are a business of scale, with high fixed costs. The division spent €2.7 billion on research and development in 2010 and still €1.9 billion in 2012, over far fewer phones. In the smartphone unit the gross margin went from 31% to 9%, which no longer covered the costs of developing and selling them.

On 3 September 2013 Microsoft agreed to buy the phone business for €3.79 billion, plus €1.65 billion for the use of Nokia's patents. Nokia's shares rose 34% that day. Microsoft completed the purchase on 25 April 2014 and [wrote off $7.5 billion on it](/articles/microsoft-under-nadella) in the fiscal year to June 2015.

## The Good Years Were Paid Out to Shareholders

Where did the money from the good years go? Share buybacks and dividends per year, at their highest from 2005 to 2008 and much lower after that:

{% capture code_cash %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NOKIA.HE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-01-01", end_date="2013-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement().T / 1e9
cash_flow.index = cash_flow.index.astype(str)
paid = cash_flow[["Common Stock Purchased", "Common Dividends Paid"]].abs()
free_cash_flow = cash_flow["Free Cash Flow"]

total_paid = paid.loc["2003":"2008"].sum()
total_free_cash_flow = free_cash_flow.loc["2003":"2008"].sum()

balance = toolkit.get_balance_sheet_statement().T / 1e9
balance.index = balance.index.astype(str)
cash_and_debt = balance[["Cash and Short Term Investments", "Total Debt"]]
```
{% endcapture %}
{% include ft-chart.html id="nok-cash" src="/assets/data/article-charts.json" label="Nokia's share buybacks and dividends, free cash flow, and cash and debt at the end of the year, in billions of euros, 2003 to 2013" code=code_cash mcp="What were Nokia's (NOKIA.HE) share buybacks, dividends paid, free cash flow, cash and short-term investments and total debt in each year from 2003 to 2013, in euros?" %}

**Nokia bought back €18.6 billion of its own shares between 2003 and 2008, almost five times what the phone business was sold for.** Including €9.7 billion of dividends it paid out €28.3 billion in those six years, more than the €25.0 billion of free cash flow it made. In 2007 and 2008, the last two years with buybacks, the share price averaged €19.

I wouldn't conclude that this money would have saved the phones. The division spent around €3 billion a year on research and development, so it wasn't short of money for a better smartphone. It does show how confident the company was. There were no buybacks from 2009 to 2013 and no dividend for 2012. What helped Nokia through was that its debt had stayed below its cash, with €10.4 billion in cash against €5.5 billion of debt at the end of 2012.

## Then and Now: Fossil Kept Its Margin and Lost Its Sales

Fossil is a much smaller company that met the same competitor. It makes fashion watches, under its own name and for brands such as Michael Kors, and on 24 April 2015 the Apple Watch went on sale. Fossil and the S&P 500 from that day to the end of 2024, with its revenue and operating income in the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["FOSL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2024-12-31", benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)
rebased = prices / prices.loc["2015-04-24"] * 100
at_the_end = rebased.loc["2024-12-31"]

income = toolkit.get_income_statement().T
income.index = income.index.astype(str)
revenue = income["Revenue"] / 1e9
operating_income = income["Operating Income"] / 1e6
gross_margin = income["Gross Profit"] / income["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="nok-then-now" src="/assets/data/article-charts.json" label="Share price of Fossil Group and the S&P 500, weekly closing prices with 24 April 2015 set to 100, and Fossil's revenue in billions and operating income in millions of dollars per fiscal year, 2012 to 2024" code=code_then_now mcp="What were the closing prices of Fossil Group (FOSL) and the S&P 500 (^GSPC) on 24 April 2015 and 31 December 2024, and what were Fossil's revenue, gross margin and operating income in each year from 2012 to 2024?" %}

**Fossil's revenue went from $3.5 billion in 2014 to $1.1 billion in 2024, and its shares lost 98% from the day the Apple Watch arrived.** Like Nokia, it turned to somebody else's software, in this case Google's Wear OS, to build its own smartwatches, and in 2020 these made up 12% of its sales. In January 2024 it gave up on them and went back to traditional watches.

The warning came through a different number, though. Fossil's gross margin was 57% in 2014 and 52% in 2024, which suggests that it mostly held its prices and lost buyers. Nokia kept its buyers for three years and gave up the price. Revenue went down at both companies years before the first operating loss, but revenue alone doesn't say which of the two it was.

So for a hardware company whose market is being redefined, I would split revenue into units and average price every year, and do it for the most expensive products separately. A falling average price with a stable gross margin is a company that moves into cheaper markets, as Nokia did up to 2007. When the two fall together, as they did at Nokia in 2009 and 2010, the leader is losing its best-paying customers, whatever its market share says. A company that recovers its margin at the lower price would prove that reading wrong.

### Data and method

**Source:** the daily closing prices of Nokia in Helsinki, Fossil, the Euro Stoxx 50 and the S&P 500 and the yearly statements of Nokia and Fossil are from FinancialModelingPrep. Sales, profit, units and market shares of the phone division are from Nokia's annual reports on Form 20-F for [2006](https://www.sec.gov/Archives/edgar/data/924613/000115697307000374/u51811e20vf.htm){:target="_blank"}, [2007](https://www.sec.gov/Archives/edgar/data/924613/000095012308003172/u54931e20vf.htm){:target="_blank"}, [2008](https://www.sec.gov/Archives/edgar/data/924613/000115697309000127/u06062e20vf.htm){:target="_blank"}, [2009](https://www.sec.gov/Archives/edgar/data/924613/000095012310023881/u08203e20vf.htm){:target="_blank"}, [2010](https://www.sec.gov/Archives/edgar/data/924613/000095012311024458/u10545e20vf.htm){:target="_blank"}, [2011](https://www.sec.gov/Archives/edgar/data/924613/000119312512102386/d290219d20f.htm){:target="_blank"}, [2012](https://www.sec.gov/Archives/edgar/data/924613/000119312513095072/d484054d20f.htm){:target="_blank"} and [2013](https://www.sec.gov/Archives/edgar/data/924613/000119312514169071/d682897d20f.htm){:target="_blank"}. iPhone units are from Apple's Form 10-K for [2010](https://www.sec.gov/Archives/edgar/data/320193/000119312510238044/d10k.htm){:target="_blank"} and [2012](https://www.sec.gov/Archives/edgar/data/320193/000119312512444068/d411355d10k.htm){:target="_blank"}. The memo is quoted from [Engadget](https://www.engadget.com/2011/02/08/nokia-ceo-stephen-elop-rallies-troops-in-brutally-honest-burnin/){:target="_blank"} (8 February 2011) and the sale price is from [Microsoft's release of 3 September 2013](https://news.microsoft.com/2013/09/03/microsoft-to-acquire-nokias-devices-services-business-license-nokias-patents-and-mapping-services/){:target="_blank"}. Microsoft's write-off is from its [Form 10-K for the year to June 2015](https://www.sec.gov/Archives/edgar/data/789019/000119312515272806/d918813d10k.htm){:target="_blank"}. Fossil's smartwatch sales are from its [Form 10-K for 2020](https://www.sec.gov/Archives/edgar/data/883569/000088356921000010/fosl-20210102.htm){:target="_blank"}, its exit from [Engadget](https://www.engadget.com/fossil-is-done-making-smartwatches-but-will-keep-releasing-updates-for-a-few-years-161958128.html){:target="_blank"} (27 January 2024), and the date of the Apple Watch from [Apple](https://www.apple.com/newsroom/2015/03/09Apple-Watch-Available-in-Nine-Countries-on-April-24/){:target="_blank"}.

**How the series is built:** the phone division is Devices & Services. For each year I use the figure from the following year's report where Nokia restated it, so 2006 comes from the report for 2008 and 2010 from the one for 2011. The figures for 2013 are the part sold to Microsoft, shown as discontinued operations.

**What I did to it:** share prices are set to 100 on 7 November 2007 for Nokia and on 24 April 2015 for Fossil. The average price is the division's net sales divided by the phones sold, so it includes services and patent income. The average smartphone price is the one in Nokia's report for 2010. The parts of a fall are logarithms of the change in each part, divided by the logarithm of the total change. Earnings per share for 2007 leave out the €1,879 million non-taxable gain on the formation of Nokia Siemens Networks.

**Limits:** the market shares are Nokia's own estimates, and it changed its definition of the market in 2010, so I only use them as an order of magnitude. The average price mixes phones, countries and currencies, and I can't separate a cheaper mix from a price cut on the same phone. The cash figures are for the whole group, including its network business.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, with the figures from the annual reports written out in it. The MCP button has a question that returns the prices and the statements of the companies. The units and the figures of the phone division are only in the reports.

**Further reading:** Timo Vuori and Quy Huy, "[Distributed Attention and Shared Emotions in the Innovation Process: How Nokia Lost the Smartphone Battle](https://doi.org/10.1177/0001839215606951){:target="_blank"}" (Administrative Science Quarterly, 2016), on how fear inside the company kept bad news about its software from reaching the top. Yves Doz and Keeley Wilson, "[Ringtone: Exploring the Rise and Fall of Nokia in Mobile Phones](https://academic.oup.com/book/12610){:target="_blank"}" (Oxford University Press, 2017).

{% include ft-charts-script.html %}
