---
title: "Netflix's Qwikster Crisis: The Price Rise Did the Damage"
seo_title: "Netflix and Qwikster in 2011: The Price Rise Did the Damage"
date: 2027-07-13 15:00:00 +0200
last_modified_at: 2027-07-13
permalink: /articles/netflix-qwikster-2011
excerpt: "Netflix lost 800,000 US subscribers and 79% of its share price in 2011. Almost half of the share price was gone before anyone had heard of Qwikster, and the subscribers were back within two quarters."
description: "Netflix and Qwikster in 2011: a 60% price rise cost 800,000 US subscribers and 79% of the share price, while the 2012 profit fall came mostly from abroad."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Netflix split its DVD and streaming plans, apologised, announced a second company name and withdrew it, all within three months. The name is what people remember, but the customers left over the price."
key_points:
  - "Netflix's shares had lost 48% by 16 September 2011, two days before the company announced the name Qwikster, and 79% by 25 November 2011."
  - "The number of US subscribers fell from 24.59 million to 23.79 million in the third quarter of 2011 and was back above its old level, at 26.07 million, by the end of March 2012."
  - "Operating income fell from $376 million in 2011 to $50 million in 2012, and $286 million of that fall was a larger loss outside the US, which limits how much of the fall in profit can be blamed on the price rise."
cover:
  image: /assets/images/articles/netflix-qwikster-2011/cover.jpg
  alt: "Close-up of the laser unit inside a DVD player, with a small blue lens on a metal carriage, copper coils, screws and an orange ribbon circuit."
  credit: "Laser of a DVD player, Thomas Bresson, March 2012, CC BY 3.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:2012-03-18_09-40-50-laser-lecteur-DVD-30f.jpg"
  position: "50% 45%"
  creator: "Thomas Bresson"
  license: "https://creativecommons.org/licenses/by/3.0/"
---

On 13 July 2011 Netflix's shares closed at about $299, the highest price they had reached. The day before, the company had announced that customers who wanted both DVDs by post and streaming would pay $15.98 a month instead of $9.99. By 25 November the shares were at $63.86, 79% lower.

How much of that came from Qwikster, the new name for the DVD service that Netflix announced in September and withdrew in October? Not much, because the shares had lost 48% before the name was public, and Netflix itself called the effect of the name relatively minor next to that of the price. The damage to the customer base was also smaller than the fall in the share price suggests. That matters when you value a subscription business, since a price rise shows how many customers leave and how much of the valuation depended on none of them leaving. I follow both through Netflix's daily share price, its quarterly statements for 2010 to 2013 and the subscriber numbers in its letters to shareholders.

## More Than Half the Fall Came Before the Name

Netflix had been one service with two ways to watch. The new plans charged $7.99 for each, which was a rise of 60% for someone who kept both and took one disc at a time. New customers paid it immediately and existing ones from September. Netflix and the S&P 500, both set to 100 on 13 July 2011, with two steep drops in September and October:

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
{% include ft-chart.html id="qk-price" src="/assets/data/article-charts.json" label="Share price of Netflix and the S&P 500, closing prices with 13 July 2011 set to 100, daily from July to December 2011 and weekly from January 2010 to December 2013 and December 2025" code=code_price mcp="What were the daily closing prices of Netflix (NFLX) and the S&P 500 (^GSPC) from 1 July 2011 to 31 December 2025, how far was Netflix below its close of 13 July 2011 on 16 September and on 25 November 2011, how much did it fall on 25 October 2011, and how many times its close of 13 July 2011 was each on 31 December 2025?" %}

**Netflix had lost 48% by Friday 16 September 2011, and the name Qwikster was announced on Sunday 18 September.** The largest part of that came on 15 September, when the company lowered its forecast for US subscribers and the shares fell 19%. In the same period the S&P 500 lost 8%.

After that, in a blog post that started with an apology, chief executive Reed Hastings wrote that the DVD service would be called Qwikster, with its own website and its own bill. On 10 October he withdrew it, and the prices stayed. On 24 October Netflix reported how many customers had left, and the next day the shares fell 35%.

In the letter that came with those results Netflix wrote that it had misjudged how quickly it could move to the new prices. The branding had caused "a temporary cancellation surge", but compared to the price change "its impact was relatively minor". Coca-Cola had gone through something similar with a product instead of a price, and [brought the old Coke back after 79 days](/articles/new-coke-1985).

Over a longer period the 2011 fall looks small. At the end of December 2025 Netflix's shares were at 22 times their close of 13 July 2011, while the S&P 500 was at 5.2 times. They had been higher in June 2025, at 31 times, and lost 30% from that high to the end of the year.

## The Subscribers Were Back Within Two Quarters

The loss came after a year in which the number of US subscribers had grown by 64%. Subscribers at the end of each quarter, with one step down in 2011 and the two plans going separate ways after it:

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

**Netflix lost 800,000 US subscribers in the third quarter of 2011, 3.3% of the total, and by the end of March 2012 it had 1.5 million more than before the price rise.** The loss was small next to the number of customers Netflix had, although it was large next to what it had been adding, since 1.8 million people had joined in the same quarter a year earlier.

The change was in what people paid for. DVD subscriptions fell by 2.8 million in the last quarter of 2011 alone, a fifth of all DVD subscriptions, and halved between September 2011 and the end of 2013. Streaming grew in every quarter. That was the direction Netflix wanted to go in, only it arrived there faster than planned, and the DVD customers who left were the more profitable ones.

In the fourth quarter of 2011, the first for which Netflix split the figures, DVDs brought in $194 million of contribution profit on $370 million of revenue. Contribution profit is revenue minus the cost of the service and marketing. Streaming in the US made $52 million on $476 million, so a dollar of DVD revenue was worth almost five times as much.

## Most of the Lost Profit Was Outside the US

In 2012 operating income fell 87%, which is easy to read as the bill for the price rise. The split between the US and the other countries points elsewhere:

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

**Operating income fell by $326 million in 2012, and $286 million of that was a larger loss in the countries outside the US.** Netflix had started in Latin America in September 2011 and in the UK and Ireland in January 2012, and a new country costs money for content and marketing before it has enough subscribers. Another $63 million went to technology, development and overhead. The contribution profit of the US went up by $23 million.

That doesn't make the price rise free. The US had added $342 million of contribution profit in 2011, a rise of 65%, and in 2012 it added 3%. Netflix had planned the expansion with a growing US business to pay for it, and the growth stopped in the year the bills came. The numbers can't show what the US would have earned without the price rise, since part of the slowdown came from the higher spending on streaming content that the price rise was meant to pay for.

Most of the fall in the share price down to its lowest point came from a lower valuation. At the peak the shares cost 85 times the earnings of the last four published quarters, and at the low of 25 September 2012, at $53.80, 30 times. In between, those earnings fell from $3.51 to $1.82 per share. In log terms, which lets the two parts add up, the lower ratio explains 62% of the fall of 82% and the lower earnings 38%.

## Bought at $222, Sold at $70

Netflix went into the summer of 2011 buying back its own shares, and by November it needed capital. What it paid for shares and what it raised by selling them, with the direction turning in one quarter:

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

**In the first nine months of 2011 Netflix spent $200 million on 0.9 million of its own shares, $222 each on average, and in November it sold 2.9 million new shares at $70 to raise the same $200 million.** For the same amount of money it gave out more than three times as many shares as it had taken in. An investment firm with a seat on Netflix's board lent it another $200 million through a convertible note without interest, which could be exchanged for shares at $85.80.

The company didn't run out of money. It had $366 million at the end of September, and after the two deals $798 million. Netflix described the new capital as a safety net and said it had decided on it because of the pain from the price changes and the effect on its outlook for 2012. I find this the most telling cost. It came from the share price rather than from the customers, and it diluted existing shareholders by about 5% to cover a year in which the company ended up making a small profit.

It took until 10 September 2013 for the shares to close above the level of July 2011. The largest step was on 24 January 2013, when they rose 42% in a day after Netflix reported that it had added 2 million streaming members in the US in three months.

## Then and Now: Unity Took Back Its Fee and Ended 42% Lower

Unity makes software with which other companies build games. On 12 September 2023 it announced a Runtime Fee: from January 2024, developers above a certain size would pay up to $0.20 for each new installation of their game, on top of their subscription. Unity's shares and the S&P 500 from September 2023 to the end of 2024, where the line recovers once and then falls much further:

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

**Unity's shares lost 19% in the ten days after the announcement and were 42% lower at the end of 2024, while the S&P 500 had gained 32%.** On 22 September 2023 Unity apologised, exempted its free plan and games with less than $1 million of yearly revenue, and left the fee only for games made with its next version. On 9 October its chief executive left. A year after the announcement, on 12 September 2024, Unity cancelled the fee before it had taken effect and raised the price of its subscriptions instead.

Its annual report for 2023 describes a boycott and customers who held back on new contracts and renewals. But the shares were above their old level again in December 2023, and the larger fall came in 2024, when Unity closed or ran down parts of its business. So for Unity as well the price change explains only part of the fall.

Both companies changed the price for customers they already had, and in both cases an announcement was followed by an apology and a partial retreat. They differ in what was kept. Netflix withdrew the name and held on to the price, and its customers paid by the month, so they could leave and come back easily. Unity's customers build their games on its software, which makes leaving slower and, in my view, coming back slower as well. For a price rise at a subscription business I would therefore read the number of customers next to the profit per plan and the price-to-earnings ratio going in. At 85 times earnings, losing 3.3% of the subscribers was enough.

### Data and method

**Source:** the daily closing prices of Netflix, Unity and the S&P 500 and the quarterly statements of both companies are from FinancialModelingPrep. Subscribers and contribution profit are from Netflix's letters to shareholders, filed with the SEC, mainly those of [25 July 2011](https://www.sec.gov/Archives/edgar/data/1065280/000119312511196126/dex991.htm){:target="_blank"}, [24 October 2011](https://www.sec.gov/Archives/edgar/data/1065280/000119312511278716/d246709dex991.htm){:target="_blank"}, [25 January 2012](https://www.sec.gov/Archives/edgar/data/1065280/000119312512023436/d290258dex991.htm){:target="_blank"}, [23 January 2013](https://www.sec.gov/Archives/edgar/data/1065280/000106528013000005/nflx-0123112xex991.htm){:target="_blank"} and [22 January 2014](https://www.sec.gov/Archives/edgar/data/1065280/000106528014000003/nflx-123113ex991.htm){:target="_blank"}. The lower forecast is from the [letter of 15 September 2011](https://www.sec.gov/Archives/edgar/data/1065280/000119312511248698/d231910dex991.htm){:target="_blank"}, the share purchases and the sale from the [annual report on Form 10-K for 2011](https://www.sec.gov/Archives/edgar/data/1065280/000119312512053009/d260328d10k.htm){:target="_blank"} and the note from the [filing of 21 November 2011](https://www.sec.gov/Archives/edgar/data/1065280/000119312511318584/d259954d8k.htm){:target="_blank"}. The dates of the announcements are from [TidBITS](https://tidbits.com/2011/07/12/netflix-separates-dvd-and-streaming-plans-raising-prices/){:target="_blank"} (12 July 2011), [The Christian Science Monitor](https://www.csmonitor.com/Business/2011/0919/Qwikster-Netflix-DVD-rentals-get-a-new-name){:target="_blank"} (19 September 2011) and [CBS News](https://www.cbsnews.com/news/qwikster-we-hardly-knew-ye){:target="_blank"} (10 October 2011). Unity is from [Game Informer](https://gameinformer.com/2023/09/12/unity-introduces-controversial-per-install-fee-several-indie-devs-respond){:target="_blank"} (12 September 2023), Unity's [letter of 22 September 2023](https://unity.com/blog/an-open-letter-to-our-community){:target="_blank"}, its [release of 9 October 2023](https://www.sec.gov/Archives/edgar/data/1810806/000119312523253118/d551719dex991.htm){:target="_blank"}, its [cancellation of 12 September 2024](https://unity.com/blog/unity-is-canceling-the-runtime-fee){:target="_blank"} and its [10-K for 2023](https://www.sec.gov/Archives/edgar/data/1810806/000181080624000053/unity-20231231.htm){:target="_blank"}.

**How the series is built:** a unique subscriber counts once, also with two plans, and free trials are included. Contribution profit is revenue minus the cost of revenue and marketing, as first reported. Share prices are adjusted for splits and leave out dividends.

**What I did to it:** the share prices are set to 100 on 13 July 2011 for Netflix and on 12 September 2023 for Unity. Amounts per share in the text are in dollars of 2011 to 2013, which is the adjusted price times 70, for the splits of 7 for 1 in 2015 and 10 for 1 in 2025. Earnings per share are net income divided by the diluted number of shares, added up over the last four quarters that had been published on the day. The shares of 62% and 38% are the logarithms of the change in the ratio and in those earnings, each divided by the logarithm of the change in the price. The change in operating income is split into the change in contribution profit of the US and of the other countries, with the rest as other operating costs.

**Limits:** adjusted prices from before November 2011 are rounded to cents, so $299 can be off by some tens of cents. Netflix counted its members slightly differently from the first quarter of 2012, which it said lowered the total by less than 200,000. The share price also moved on news about content deals and competitors, and the dates alone can't separate those from the price rise.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, with the figures from the letters written out in it. The MCP button has a question that returns the prices and the statements, but not the subscribers and the contribution profit, which only the letters have.

**Further reading:** Daniel Kahneman, Jack L. Knetsch and Richard Thaler, "[Fairness as a Constraint on Profit Seeking: Entitlements in the Market](https://ideas.repec.org/a/aea/aecrev/v76y1986i4p728-41.html){:target="_blank"}" (American Economic Review, 1986), on which price rises customers accept and which they call unfair. Netflix, [letter to shareholders of 24 October 2011](https://www.sec.gov/Archives/edgar/data/1065280/000119312511278716/d246709dex991.htm){:target="_blank"}, with the company's own account of what went wrong.

{% include ft-charts-script.html %}
