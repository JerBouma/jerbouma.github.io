---
title: "Nokia's Smartphone Decline: Prices Fell Before Volume"
date: 2028-04-18 15:00:00 +0200
last_modified_at: 2027-08-10
permalink: /articles/nokia-decline-smartphones
excerpt: "For years Nokia made more phones than anyone, and it still did when its phone business began to fail. The trouble showed up first in what each phone earned."
description: "Nokia's decline in smartphones in numbers: from 2007 to 2010 it sold 4% more phones at 25% lower prices and lost half its phone profit. Then volumes went too."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Nokia made more phones than anyone, and the iPhone did not change that at first. What changed was quieter, and it showed up years before the shares collapsed."
cover:
  image: /assets/images/articles/nokia-decline-smartphones/cover.jpg
  alt: "A large curved office building of glass and steel on the waterfront in Espoo, Finland, with buoys in the water in front of it under a clear sky."
  credit: "Nokia's former headquarters in Keilaniemi, Espoo, cropped from a photo by -Majestic-, August 2003, CC BY-SA 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Nokia_HQ.jpg"
  position: "50% 45%"
  creator: "-Majestic-"
  license: "https://creativecommons.org/licenses/by-sa/3.0/"
---

In 2007 the Finnish company Nokia was the largest maker of mobile phones in the world. Its phones were the cheap, sturdy handsets that millions of people in Asia and Africa bought as their first phone, and also many of the expensive models that business people carried. That summer Apple, a computer company, started selling the first iPhone in the United States, a phone with a touch screen and hardly any buttons.

For the next three years Nokia kept selling more phones than anyone, about one in every three sold in the world in 2010. Yet by 2012 its phone business was making a loss, and a year later it was sold. How does a market leader lose while it is still selling more phones than anyone? I follow that question through the reports of Nokia's phone division from 2006 to 2013, next to its share price and its yearly statements.

## A Memo About a Burning Platform

The moment most people remember came in February 2011. Stephen Elop had come over from Microsoft the previous autumn to become chief executive, and was neither Finnish nor raised inside the company. He now wrote to his staff about a man on an oil platform in the North Sea. The man woke to an explosion, saw the platform on fire, jumped into the sea and survived. Nokia, Elop wrote, was standing on such a platform: "The first iPhone shipped in 2007, and we still don't have a product that is close to their experience."[^memo]

The memo leaked to the press, and on 11 February Nokia announced that its smartphones would from then on run on Microsoft's Windows Phone. Its shares lost about a seventh of their value that day. Set against the Euro Stoxx 50, the index of the largest companies in the euro area, the shares had been struggling for much longer:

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

**By the day of that announcement, three quarters of the fall from the high of 2007 to the low of 2012 had already happened.**

The financial crisis of 2008 was part of it, since share prices fell everywhere, but Nokia fell much further than the market. Investors were also not simply paying less for the same profit, as they did for [Netflix in 2022](/articles/netflix-subscriber-loss-2022). Nokia's earnings per share fell sharply from 2007 to 2010, and the lower earnings explain most of what happened to the share price in those years.

The shares never came back. In December 2025 they were about 80% below their level of November 2007, while the Euro Stoxx 50 stood about a third higher. By then Nokia mainly made the equipment that mobile networks run on.

## Nokia Sold More Phones in 2010 Than in 2007

The problem Elop described was older than his time at Nokia, but it didn't show in the number that phone makers liked to report, the phones they sold. What each phone brought in told a different story:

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

**In 2010 Nokia sold slightly more phones than in 2007 and received about a quarter less for each one.**

A falling average price isn't bad news by itself. Nokia sold hundreds of millions of simple phones in Asia and Africa, where the number of people with a mobile phone grew fast in those years, and those markets had been pulling the average down since before the iPhone. As long as the phones also became cheaper to make, that was fine: in 2007 the average price fell and the profit of the phone division still rose by more than half. After that the costs no longer came down as fast as the prices, and more and more of the expensive phones, the ones that earned the most on each sale, were made by others. From 2007 to 2010 the division's profit more than halved.

## Squeezed From Above and Below

Nokia wasn't late to the smartphone. It had sold smartphones for years before the iPhone, running its own software, Symbian, and in 2007 it estimated that about half of all smartphones sold in the world were its own.[^nokia2007] Apple started far behind it:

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

**Nokia's best smartphone year was 2010, and in that year the average price of its smartphones fell by a fifth.**

That year Nokia sold more smartphones than ever, far more than Apple, so on volumes it was winning. At the top of the market Apple was taking over: of all phones that cost more than $300, Elop wrote, Apple sold a quarter in 2008 and 61% in 2010. Next to that, Google's Android, which other phone makers such as Samsung and HTC could use without building their own software, was filling the rest of the market. "Android came on the scene just over 2 years ago," the memo went on, "and this week they took our leadership position in smartphone volumes." Nokia's growth was in the cheaper part of the market, where it earned the least on each phone.

The move to Windows Phone meant the end of Symbian, and buyers turned away from Symbian. Nokia had hoped to sell about 150 million more Symbian phones while it moved over to Windows, but few people wanted a phone whose software had been given an end date, and the shops and mobile operators that sold them lost patience with it too. In 2011 and 2012 together Nokia sold fewer smartphones than that, its new Windows phones included. Whether another choice, such as Android, would have ended better can't be read from these numbers.

## Two Years That Took the Profit

From 2011 Nokia sold fewer phones as well as cheaper ones, and the phone division went downhill quickly:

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

**Between 2010 and 2012 the sales of the phone division almost halved, and a profit of €3.5 billion became a loss.**

China was hit hardest, and there Nokia sold about two thirds fewer phones in 2012 than two years earlier. Phones are a business of scale. The engineers who write the software, the factories and the marketing cost about the same however many phones a company sells, and Nokia kept spending heavily on research and development while it sold far fewer of them.

The end of Nokia's phones came in September 2013, when Microsoft agreed to buy the business for €3.8 billion, plus a payment for the use of Nokia's patents.[^microsoft] Nokia's shares rose by a third that day. Microsoft completed the purchase in the spring of 2014 and [wrote off most of it](/articles/microsoft-under-nadella) a year later, so it didn't work out for the buyer either.

## Where the Money of the Good Years Went

Before all this, Nokia had been very profitable for a long time, and most of that money went back to its shareholders:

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

**From 2003 to 2008 Nokia bought back about €19 billion of its own shares, almost five times what Microsoft later paid for the phone business.**

Together with the dividends, it paid its shareholders more in those six years than its free cash flow, the cash left over after running the business and investing in it. In 2007 and 2008, the last two years with buybacks, the shares traded far above where they would stand a few years later.

I wouldn't conclude that this money would have saved the phones. The division spent around €3 billion a year on research and development, so it wasn't short of money to build a better smartphone. What the buybacks do show is how sure the company was of its position. The buybacks stopped in 2009, and Nokia paid no dividend at all on its 2012 results. What helped Nokia through the bad years was that it had kept more cash than debt, so it never ran short of money while the phone business was making losses.

## Then and Now: Fossil Lost Two Thirds of Its Sales

Fossil is a much smaller company that ran into the same competitor, Apple, a few years later. It makes fashion watches, under its own name and for brands such as Michael Kors, and in April 2015 the Apple Watch went on sale. From that day Fossil went a very different way from the S&P 500:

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

**Fossil's revenue fell by about two thirds in ten years, and its shares lost almost all of their value from the day the Apple Watch arrived.**

Like Nokia, it turned to somebody else's software, in this case Google's Wear OS, to build smartwatches of its own, and in 2020 they made up about an eighth of its sales.[^fossil10k] In January 2024 it gave up on them and went back to traditional watches.[^fossil]

At Fossil it is harder to tell what happened. Its gross margin, what is left of each dollar of sales after the cost of making the watches, fell from 57% in 2014 to below 50% in 2017, and was 52% in 2024. The figures used here don't split its sales into the number of watches and their price, so they can't say how much was down to cheaper watches and how much to lost buyers. Nokia did publish its phone numbers, which show that it kept its buyers for three years, but at a much lower average price. At both companies revenue fell years before the first operating loss, but revenue alone doesn't say whether a company is losing on price or losing buyers.

So for a hardware company whose market is being redrawn by a new product, I would split revenue into units and average price every year, and do that for the most expensive products separately. A falling average price with a steady margin means a company is moving into cheaper markets, as Nokia did up to 2007. When the price and the margin fall together, as they did at Nokia from 2007 to 2010, the leader is losing its best-paying customers, whatever its market share says. A company that recovers its margin at the lower price would prove that reading wrong.

[^memo]: [Engadget, Stephen Elop's "burning platform" memo, 8 February 2011](https://www.engadget.com/2011/02/08/nokia-ceo-stephen-elop-rallies-troops-in-brutally-honest-burnin/){:target="_blank"}
[^nokia2007]: [Nokia, annual report on Form 20-F for 2007](https://www.sec.gov/Archives/edgar/data/924613/000095012308003172/u54931e20vf.htm){:target="_blank"}
[^microsoft]: [Microsoft, announcement of the purchase, 3 September 2013](https://news.microsoft.com/2013/09/03/microsoft-to-acquire-nokias-devices-services-business-license-nokias-patents-and-mapping-services/){:target="_blank"}
[^fossil10k]: [Fossil Group, annual report on Form 10-K for 2020](https://www.sec.gov/Archives/edgar/data/883569/000088356921000010/fosl-20210102.htm){:target="_blank"}
[^fossil]: [Engadget, Fossil stops making smartwatches, 27 January 2024](https://www.engadget.com/fossil-is-done-making-smartwatches-but-will-keep-releasing-updates-for-a-few-years-161958128.html){:target="_blank"}

### Data and method

**Source:** the daily closing prices of Nokia in Helsinki, Fossil, the Euro Stoxx 50 and the S&P 500 and the yearly statements of Nokia and Fossil are from FinancialModelingPrep. Sales, profit, units and market shares of the phone division are from Nokia's annual reports on Form 20-F for [2006](https://www.sec.gov/Archives/edgar/data/924613/000115697307000374/u51811e20vf.htm){:target="_blank"}, [2007](https://www.sec.gov/Archives/edgar/data/924613/000095012308003172/u54931e20vf.htm){:target="_blank"}, [2008](https://www.sec.gov/Archives/edgar/data/924613/000115697309000127/u06062e20vf.htm){:target="_blank"}, [2009](https://www.sec.gov/Archives/edgar/data/924613/000095012310023881/u08203e20vf.htm){:target="_blank"}, [2010](https://www.sec.gov/Archives/edgar/data/924613/000095012311024458/u10545e20vf.htm){:target="_blank"}, [2011](https://www.sec.gov/Archives/edgar/data/924613/000119312512102386/d290219d20f.htm){:target="_blank"}, [2012](https://www.sec.gov/Archives/edgar/data/924613/000119312513095072/d484054d20f.htm){:target="_blank"} and [2013](https://www.sec.gov/Archives/edgar/data/924613/000119312514169071/d682897d20f.htm){:target="_blank"}. iPhone units are from Apple's Form 10-K for [2010](https://www.sec.gov/Archives/edgar/data/320193/000119312510238044/d10k.htm){:target="_blank"} and [2012](https://www.sec.gov/Archives/edgar/data/320193/000119312512444068/d411355d10k.htm){:target="_blank"}. The memo is quoted from [Engadget](https://www.engadget.com/2011/02/08/nokia-ceo-stephen-elop-rallies-troops-in-brutally-honest-burnin/){:target="_blank"} (8 February 2011) and the sale price is from [Microsoft's release of 3 September 2013](https://news.microsoft.com/2013/09/03/microsoft-to-acquire-nokias-devices-services-business-license-nokias-patents-and-mapping-services/){:target="_blank"}. Microsoft's write-off is from its [Form 10-K for the year to June 2015](https://www.sec.gov/Archives/edgar/data/789019/000119312515272806/d918813d10k.htm){:target="_blank"}. Fossil's smartwatch sales are from its [Form 10-K for 2020](https://www.sec.gov/Archives/edgar/data/883569/000088356921000010/fosl-20210102.htm){:target="_blank"}, its exit from [Engadget](https://www.engadget.com/fossil-is-done-making-smartwatches-but-will-keep-releasing-updates-for-a-few-years-161958128.html){:target="_blank"} (27 January 2024), and the date of the Apple Watch from [Apple](https://www.apple.com/newsroom/2015/03/09Apple-Watch-Available-in-Nine-Countries-on-April-24/){:target="_blank"}.

**How the series is built:** the phone division is Devices & Services. For each year I use the figure from the following year's report where Nokia restated it, so 2006 comes from the report for 2008 and 2010 from the one for 2011. The figures for 2013 are the part sold to Microsoft, shown as discontinued operations.

**What I did to it:** share prices are set to 100 on 7 November 2007 for Nokia and on 24 April 2015 for Fossil. The average price is the division's net sales divided by the phones sold, so it includes services and patent income. The average smartphone price is the one in Nokia's report for 2010. The parts of a fall are logarithms of the change in each part, divided by the logarithm of the total change. Earnings per share for 2007 leave out the €1,879 million non-taxable gain on the formation of Nokia Siemens Networks.

**Limits:** the market shares are Nokia's own estimates, and it changed its definition of the market in 2010, so I only use them as an order of magnitude. The average price mixes phones, countries and currencies, and I can't separate a cheaper mix from a price cut on the same phone. The cash figures are for the whole group, including its network business.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, with the figures from the annual reports written out in it. The MCP button has a question that returns the prices and the statements of the companies. The units and the figures of the phone division are only in the reports.

**Further reading:** Timo Vuori and Quy Huy, "[Distributed Attention and Shared Emotions in the Innovation Process: How Nokia Lost the Smartphone Battle](https://doi.org/10.1177/0001839215606951){:target="_blank"}" (Administrative Science Quarterly, 2016), on how fear inside the company kept bad news about its software from reaching the top. Yves Doz and Keeley Wilson, "[Ringtone: Exploring the Rise and Fall of Nokia in Mobile Phones](https://academic.oup.com/book/12610){:target="_blank"}" (Oxford University Press, 2017).

{% include ft-charts-script.html %}
