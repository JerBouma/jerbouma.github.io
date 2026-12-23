---
title: "Netflix's Qwikster Crisis: The Price Rise Did the Damage"
seo_title: "Netflix and Qwikster in 2011: The Price Rise Did the Damage"
date: 2028-02-22 15:00:00 +0100
last_modified_at: 2027-07-13
permalink: /articles/netflix-qwikster-2011
excerpt: "In a few months of 2011 Netflix raised its prices, renamed its DVD service and took the name back, and its shares needed more than two years to recover."
description: "Netflix and Qwikster in 2011: a 60% price rise cost 800,000 US subscribers and 79% of the share price, while the 2012 profit fall came mostly from abroad."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Within three months in 2011 Netflix raised its prices, apologised to its customers and gave its DVD service a new name, then took the name back. The name is what people remember."
cover:
  image: /assets/images/articles/netflix-qwikster-2011/cover.jpg
  alt: "Close-up of the laser unit inside a DVD player, with a small blue lens on a metal carriage, copper coils, screws and an orange ribbon circuit."
  credit: "Laser of a DVD player, Thomas Bresson, March 2012, CC BY 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:2012-03-18_09-40-50-laser-lecteur-DVD-30f.jpg"
  position: "50% 45%"
  creator: "Thomas Bresson"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

In the summer of 2011 Netflix was still best known for its red envelopes. Customers picked films on its website and the DVDs came by post, and for a few years most of them had also been able to watch part of the catalogue over the internet at no extra cost. Blockbuster, the video rental chain that had once dominated the business, had filed for bankruptcy the autumn before. On 13 July 2011 Netflix's shares closed at the highest price they had ever reached, one day after the company told its customers that their plan was about to change. This is the story of the autumn that followed, and of how much of the damage really came from the part everyone remembers.

## A Price Rise Announced in July

Until then one plan had covered both ways to watch. Netflix split it in two, one for streaming and one for DVDs, and charged the same price for each, so a customer who wanted to keep both now paid 60% more.[^prices] New customers paid the new prices straight away and existing ones from September. Netflix later admitted that it had hardly explained why. Films and series for streaming were getting more expensive, while the DVDs cost about the same as before.[^october] From the day after the July announcement, Netflix's shares and the wider stock market went very different ways:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NFLX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", quarterly=True, benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# set to 100 on 13 July 2011, the day after the new prices were announced
rebased = prices / prices.loc["2011-07-13"] * 100
before_the_name = rebased.loc["2011-09-16"]
after_the_results = prices.loc["2011-10-25"] / prices.loc["2011-10-24"] - 1
lowest = rebased.loc[["2011-11-25", "2012-09-25"]]
first_years = rebased.loc[:"2013-12-31"]

# where the price stood at the end of 2025, and its highest close
end_of_2025 = rebased.loc["2025-12-31"]
highest = rebased["NFLX"].idxmax(), rebased["NFLX"].max()
since_the_highest = prices.loc["2025-12-31", "NFLX"] / prices.loc[highest[0], "NFLX"] - 1

# price-to-earnings ratio on the last four quarters published at the time, in dollars before the splits
income = toolkit.get_income_statement()
earnings_per_share = income.loc["Net Income"] / income.loc["Weighted Average Shares Diluted"] * 70
trailing = earnings_per_share.rolling(4).sum()
trailing.index = trailing.index.astype(str)

ratio_at_the_peak = prices.loc["2011-07-13", "NFLX"] * 70 / trailing["2011Q1"]
ratio_at_the_low = prices.loc["2012-09-25", "NFLX"] * 70 / trailing["2012Q2"]
```
{% endcapture %}
{% include ft-chart.html id="qk-price" src="/assets/data/article-charts.json" label="Share price of Netflix and the S&P 500, closing prices with 13 July 2011 set to 100, daily from July to December 2011 and weekly for 2010 to 2013 and 2010 to 2025" code=code_price mcp="What were the daily closing prices of Netflix (NFLX) and the S&P 500 (^GSPC) from 1 July 2011 to 31 December 2025, how far was Netflix below its close of 13 July 2011 on 16 September and on 25 November 2011, how much did it fall on 25 October 2011, and how many times its close of 13 July 2011 was each on 31 December 2025?" %}

**By the time anyone had heard of Qwikster, the shares had already lost about half their value.**

Customers cancelled faster than Netflix had expected, and in the middle of September it lowered its forecast for the number of American subscribers. The shares fell by almost a fifth that day. The stock market as a whole had a nervous summer as well, but the S&P 500 lost far less over the same weeks.

## An Apology and a Second Name

Three days later, on a Sunday, Reed Hastings, Netflix's co-founder and chief executive, published a blog post that opened with "I messed up. I owe everyone an explanation." Many members, he wrote, felt the company had lacked "respect and humility" in the way it announced the change.[^qwikster] The prices stayed. The DVD service, however, would become a separate business called Qwikster, with its own website and its own bill, so someone with both plans would from then on deal with two companies. The idea lasted about three weeks. In October Netflix dropped the name, kept the DVDs under the Netflix name, and again left the prices as they were.

**Netflix's own account put most of the damage on the price.** Late in October it reported how many customers had left, and the next day its shares fell by about a third. The letter to shareholders that came with those results was rather frank. "What we misjudged was how quickly to move there," it said about the new prices, and many long-term members had "felt shocked" by them. The name had caused "a temporary cancellation surge", but "compared to our price change, its impact was relatively minor."[^october] Coca-Cola had gone through something similar with a product instead of a price, and [brought the old Coke back after 79 days](/articles/new-coke-1985). Netflix never brought back the old price.

## Fewer Customers Left Than the Panic Suggested

In the year before the price rise the number of American subscribers had grown by almost two thirds. That growth stopped for one quarter after the price rise and then picked up again:

{% capture code_subscribers %}
```python
# pip install pandas
import pandas as pd

# millions at the end of each quarter, Netflix letters to shareholders
unique_subscribers = pd.Series(
    {
        "2010Q1": 13.97, "2010Q2": 15.00, "2010Q3": 16.80, "2010Q4": 19.50,
        "2011Q1": 22.80, "2011Q2": 24.59, "2011Q3": 23.79, "2011Q4": 24.40,
        "2012Q1": 26.07, "2012Q2": 26.49, "2012Q3": 27.51,
    }
)
plans = pd.DataFrame(
    {
        "Streaming": [21.45, 21.67, 23.41, 23.94, 25.10, 27.15, 29.17, 29.81, 31.09, 33.42],
        "DVD": [13.93, 11.17, 10.09, 9.24, 8.61, 8.22, 7.98, 7.51, 7.15, 6.93],
    },
    index=["2011Q3", "2011Q4", "2012Q1", "2012Q2", "2012Q3", "2012Q4", "2013Q1", "2013Q2", "2013Q3", "2013Q4"],
)

change = unique_subscribers.diff()
lost = change["2011Q3"], unique_subscribers.pct_change()["2011Q3"]
dvd_decline = plans["DVD"].pct_change()["2011Q4"]
```
{% endcapture %}
{% include ft-chart.html id="qk-subscribers" src="/assets/data/article-charts.json" label="Netflix's unique subscribers in the United States at the end of each quarter, first quarter of 2010 to third quarter of 2012, and its streaming and DVD subscriptions, third quarter of 2011 to fourth quarter of 2013, in millions" code=code_subscribers mcp="What was Netflix's (NFLX) revenue in each quarter from the first quarter of 2010 to the fourth quarter of 2013, and how much did it grow compared with the same quarter a year earlier?" %}

**Netflix lost about 800,000 American subscribers that summer, and within two quarters it had more than before the price rise.** Next to the size of the business that was a small loss. Next to what Netflix had been used to adding it was a large one, since in the same three months a year earlier it had gained more than twice as many subscribers as it now lost.

What changed was what people paid for. DVD subscriptions fell by a fifth in the last three months of 2011 alone and had halved by the end of 2013, while streaming grew in every quarter. That was where Netflix wanted to go, only it got there faster than planned. The DVD customers who left were also the more profitable ones. Most of the DVD library had been paid for long ago, so in the first quarter for which Netflix split its figures, a dollar of DVD revenue left almost five times as much profit before overheads as a dollar of American streaming revenue.

## The Money Went Abroad

In 2012 Netflix's operating income, the profit from running the business before interest and tax, fell by almost nine tenths, which is easy to read as the bill for the price rise. Setting the American business apart from the other countries shows where it went:

{% capture code_profit %}
```python
# pip install financetoolkit pandas
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["NFLX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2013-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().loc[["Revenue", "Operating Income"]] / 1e6
income.columns = income.columns.astype(str)

# contribution profit in millions of dollars, Netflix letters to shareholders
contribution = pd.DataFrame(
    {
        "United States": [111, 130, 130, 151.7, 186.9, 213.0, 219.4, 245.9, 212.6, 216.9, 221.6, 236.8],
        "International": [0, 0, -3, -9.4, -10.7, -9.3, -23.3, -59.7, -102.7, -89.4, -92.4, -104.8],
    },
    index=[f"{year}Q{quarter}" for year in range(2010, 2013) for quarter in range(1, 5)],
)

per_year = contribution.groupby(contribution.index.str[:4]).sum()
operating_income = income.loc["Operating Income"].groupby(income.columns.str[:4]).sum()

change = per_year.loc["2012"] - per_year.loc["2011"]
other_costs = (operating_income["2012"] - operating_income["2011"]) - change.sum()
```
{% endcapture %}
{% include ft-chart.html id="qk-profit" src="/assets/data/article-charts.json" label="Netflix's contribution profit in the United States and in other countries per quarter, 2010 to 2012, and its operating income and revenue per quarter, 2010 to 2013, in millions of dollars" code=code_profit mcp="What were Netflix's (NFLX) quarterly revenue, operating income and net income from the first quarter of 2010 to the fourth quarter of 2013, and what was its operating income in total for 2011 and for 2012?" %}

**Most of the profit that disappeared in 2012 was spent outside the US.** Around the time the price rise took effect, Netflix launched in 43 countries in Latin America, and in January 2012 it followed with the UK and Ireland.[^january] A new country needs films, series and marketing long before it has enough subscribers to pay for them, and Netflix expected large losses abroad for some time. The American business still earned a little more than the year before.

That doesn't make the price rise free. The profit of the American business had grown fast in 2011, and in 2012 it hardly grew at all. Netflix had planned its expansion with a growing home market to pay for it, and that growth stopped in the year the bills came. The figures can't show what the US would have earned without the price rise, since part of the slowdown came from the higher spending on streaming content that the price rise was meant to pay for.

Investors had also paid a great deal for that growth. At the peak in July 2011 investors paid about 85 dollars for each dollar the company had earned in the past year. Most of the fall to the low in the autumn of 2012 came from investors no longer being willing to pay that much, and less from the lower profit itself.

## Bought at $222, Sold at $70

Netflix went into the summer of 2011 buying back its own shares, and by November it was raising new capital. Within a few months it went from buyer to seller:

{% capture code_capital %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["NFLX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2013-12-31", quarterly=True, enforce_source="FinancialModelingPrep")

cash_flow = toolkit.get_cash_flow_statement() / 1e6
balance_sheet = toolkit.get_balance_sheet_statement() / 1e6

bought_back = -cash_flow.loc["Common Stock Purchased"]
sold = cash_flow.loc["Common Stock Issued"]
cash = balance_sheet.loc["Cash and Short Term Investments"]

# number of shares from the annual report for 2011, before the later splits
average_price_paid = 199_666_000 / 899_847
shares_sold_per_share_bought = 2_857_143 / 899_847
```
{% endcapture %}
{% include ft-chart.html id="qk-capital" src="/assets/data/article-charts.json" label="Shares Netflix bought back and sold per quarter, 2010 to 2012, and its cash and short-term investments at the end of each quarter, 2010 to 2013, in millions of dollars" code=code_capital mcp="How much did Netflix (NFLX) spend on buying back its own shares and how much did it raise by issuing shares in each quarter from 2010 to 2012, and what were its cash and short-term investments at the end of each quarter?" %}

**For about the same money as it had spent on its own shares earlier that year, Netflix now gave out three times as many new ones.** It raised $200 million that way and borrowed the same amount from Technology Crossover Ventures, an investment firm with a seat on Netflix's board, through a convertible note that paid no interest and could later be exchanged for shares.[^capital] Netflix was not running out of money. It called the new capital "a stronger safety-net for an aggressive, fast moving business" and said it did not intend to spend it.[^january] I find this the most telling cost of the whole episode. It came from the share price rather than from the customers, and it shrank the existing shareholders' slice of the company by about 5% in a year in which the company ended up making only a small profit.

The shares needed more than two years to get back above their level of July 2011, which they did in September 2013. The largest step came early that year, when they rose by about two fifths in a single day after Netflix reported that two million more Americans had signed up for streaming in three months. The last tab of the first chart follows the shares further: in December 2025 they were worth about 22 times their price of that July day, against about five times for the S&P 500.

## Then and Now: Unity Took Back Its Fee

Unity makes the software that many other companies use to build their games. In September 2023 it announced a Runtime Fee: from January 2024, developers above a certain size would pay up to 20 cents for each new installation of their game, on top of their subscription.[^unity] The reaction was so strong that Unity's own annual report later described a boycott and customers holding back on new contracts and renewals. Here is how the shares did from the day of the announcement to the end of 2024, next to the S&P 500:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["U"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-10-01", end_date="2024-12-31", quarterly=True, benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")

prices = toolkit.get_historical_data()["Close"].dropna()
prices.index = prices.index.astype(str)

# set to 100 on 12 September 2023, the day the fee was announced
rebased = prices.loc["2023-09-01":] / prices.loc["2023-09-12"] * 100
first_ten_days = rebased.loc["2023-09-22"]
end_of_2024 = rebased.loc["2024-12-31"]

revenue = toolkit.get_income_statement().loc["Revenue"] / 1e6
```
{% endcapture %}
{% include ft-chart.html id="qk-then-now" src="/assets/data/article-charts.json" label="Share price of Unity and the S&P 500, daily closing prices with 12 September 2023 set to 100, September 2023 to December 2024, and Unity's revenue per quarter in millions of dollars, fourth quarter of 2022 to fourth quarter of 2024" code=code_then_now mcp="What were the daily closing prices of Unity Software (U) and the S&P 500 (^GSPC) from 1 September 2023 to 31 December 2024, how far was each from its close of 12 September 2023 on 22 September 2023 and on 31 December 2024, and what was Unity's revenue in each quarter of 2023 and 2024?" %}

**Unity's shares lost about a fifth in ten days and ended 2024 more than 40% lower, while the S&P 500 gained about a third.** Ten days after the announcement Unity apologised and exempted its free plan and small games, and a few weeks later its chief executive left.[^apology] A year after the announcement it cancelled the fee before it had ever been charged, and raised the price of its subscriptions instead.[^cancel] The shares had been back above their old level at the end of 2023, though, and the larger fall came in 2024, when Unity closed or ran down parts of its business. So for Unity as well the price change explains only part of the fall.

Both companies changed the price for customers they already had, and in both cases the announcement was followed by an apology and a partial retreat. What they held on to was different. Netflix withdrew the name and kept the price, and its customers paid by the month, so they could leave and come back easily. Unity's customers build their games on its software, which makes leaving slower and, in my view, coming back slower as well. For a price rise at a subscription business I would therefore look at the number of customers next to the profit per plan, and at what the share price already assumed going in. When a share price assumes that hardly anyone will leave, a small loss of customers is enough to bring it down.

[^prices]: [TidBITS, "Netflix Separates DVD and Streaming Plans, Raising Prices", 12 July 2011](https://tidbits.com/2011/07/12/netflix-separates-dvd-and-streaming-plans-raising-prices/){:target="_blank"}
[^qwikster]: [The Christian Science Monitor, "Qwikster: Netflix DVD rentals get a new name", 19 September 2011](https://www.csmonitor.com/Business/2011/0919/Qwikster-Netflix-DVD-rentals-get-a-new-name){:target="_blank"}
[^october]: [Netflix, letter to shareholders of 24 October 2011](https://www.sec.gov/Archives/edgar/data/1065280/000119312511278716/d246709dex991.htm){:target="_blank"}
[^january]: [Netflix, letter to shareholders of 25 January 2012](https://www.sec.gov/Archives/edgar/data/1065280/000119312512023436/d290258dex991.htm){:target="_blank"}
[^capital]: [Netflix, filing on Form 8-K of 21 November 2011 on the convertible notes](https://www.sec.gov/Archives/edgar/data/1065280/000119312511318584/d259954d8k.htm){:target="_blank"}
[^unity]: [Game Informer on the Runtime Fee, 12 September 2023](https://gameinformer.com/2023/09/12/unity-introduces-controversial-per-install-fee-several-indie-devs-respond){:target="_blank"}
[^apology]: [Unity, "An open letter to our community", 22 September 2023](https://unity.com/blog/an-open-letter-to-our-community){:target="_blank"}
[^cancel]: [Unity, "Unity is canceling the Runtime Fee", 12 September 2024](https://unity.com/blog/unity-is-canceling-the-runtime-fee){:target="_blank"}

### Data and method

**Source:** the daily closing prices of Netflix, Unity and the S&P 500 and the quarterly statements of both companies are from FinancialModelingPrep. Subscribers and contribution profit are from Netflix's letters to shareholders, filed with the SEC, mainly those of [25 July 2011](https://www.sec.gov/Archives/edgar/data/1065280/000119312511196126/dex991.htm){:target="_blank"}, [24 October 2011](https://www.sec.gov/Archives/edgar/data/1065280/000119312511278716/d246709dex991.htm){:target="_blank"}, [25 January 2012](https://www.sec.gov/Archives/edgar/data/1065280/000119312512023436/d290258dex991.htm){:target="_blank"}, [23 January 2013](https://www.sec.gov/Archives/edgar/data/1065280/000106528013000005/nflx-0123112xex991.htm){:target="_blank"} and [22 January 2014](https://www.sec.gov/Archives/edgar/data/1065280/000106528014000003/nflx-123113ex991.htm){:target="_blank"}. The lower forecast is from the [letter of 15 September 2011](https://www.sec.gov/Archives/edgar/data/1065280/000119312511248698/d231910dex991.htm){:target="_blank"}, the share purchases and the sale from the [annual report on Form 10-K for 2011](https://www.sec.gov/Archives/edgar/data/1065280/000119312512053009/d260328d10k.htm){:target="_blank"}. The withdrawal of Qwikster is from [CBS News](https://www.cbsnews.com/news/qwikster-we-hardly-knew-ye){:target="_blank"} (10 October 2011), the departure of Unity's chief executive from its [release of 9 October 2023](https://www.sec.gov/Archives/edgar/data/1810806/000119312523253118/d551719dex991.htm){:target="_blank"} and the boycott from its [10-K for 2023](https://www.sec.gov/Archives/edgar/data/1810806/000181080624000053/unity-20231231.htm){:target="_blank"}. The other events are from the sources in the notes.

**How the series is built:** a unique subscriber counts once, also with two plans, and free trials are included. Contribution profit is revenue minus the cost of revenue and marketing, as first reported. Share prices are adjusted for splits and leave out dividends.

**What I did to it:** the share prices are set to 100 on 13 July 2011 for Netflix and on 12 September 2023 for Unity. Amounts per share in the text are in dollars of 2011 to 2013, which is the adjusted price times 70, for the splits of 7 for 1 in 2015 and 10 for 1 in 2025. Earnings per share are net income divided by the diluted number of shares, added up over the last four quarters that had been published on the day. The split of the fall into 62% and 38%, given in the notes of the first chart, uses the logarithms of the change in the ratio and in those earnings, each divided by the logarithm of the change in the price. The change in operating income is split into the change in contribution profit of the US and of the other countries, with the rest as other operating costs.

**Limits:** adjusted prices from before November 2011 are rounded to cents, so the daily prices of 2011 can be off by some tens of cents in dollars of the time. Netflix counted its members slightly differently from the first quarter of 2012, which it said lowered the total by less than 200,000. The share price also moved on news about content deals and competitors, and the dates alone can't separate those from the price rise.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, with the figures from the letters written out in it. The MCP button has a question that returns the prices and the statements, but not the subscribers and the contribution profit, which only the letters have.

**Further reading:** Daniel Kahneman, Jack L. Knetsch and Richard Thaler, "[Fairness as a Constraint on Profit Seeking: Entitlements in the Market](https://ideas.repec.org/a/aea/aecrev/v76y1986i4p728-41.html){:target="_blank"}" (American Economic Review, 1986), on which price rises customers accept and which they call unfair. Netflix, [letter to shareholders of 24 October 2011](https://www.sec.gov/Archives/edgar/data/1065280/000119312511278716/d246709dex991.htm){:target="_blank"}, with the company's own account of what went wrong.

{% include ft-charts-script.html %}
