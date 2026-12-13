---
title: "New Coke 1985: Coca-Cola Shares Lagged 12%, Then Recovered"
seo_title: "New Coke 1985: What It Did to Coca-Cola's Share Price"
date: 2027-02-23 15:00:00 +0100
last_modified_at: 2027-02-23
permalink: /articles/new-coke-1985
excerpt: "Coca-Cola's shares stood 11.8% lower against the S&P 500 on 5 July 1985 than on the day before New Coke was announced. The old formula returned on 11 July, and the gap with the index was closed on 14 November 1985."
description: "New Coke in 1985 in numbers: Coca-Cola's shares fell 2.0% on the announcement, lagged the S&P 500 by 11.8% after ten weeks and had closed the gap by November."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "New Coke is the best-known product failure in marketing. In Coca-Cola's share price it is a dip of seven months, and in the annual accounts it cannot be found."
key_points:
  - "Coca-Cola's shares fell 2.0% on 23 April 1985, the day the new formula was announced, while PepsiCo's rose 3.8% and the S&P 500 rose 0.7%. Coca-Cola fell at least as much on six other days of that year."
  - "On 5 July 1985 the shares stood 11.8% lower against the S&P 500 than on 22 April. They rose 11.4% in the four trading days to 11 July, the day the old formula returned."
  - "The gap with the index was closed on 14 November 1985, and revenue rose 9.7% in 1986. Sonos could not put its old app back in 2024, and its shares were 19.5% below their starting level eight months later."
cover:
  image: /assets/images/articles/new-coke-1985/cover.jpg
  alt: "A glass of dark cola seen from above, filled to the rim with ice cubes and two slices of lemon, on a grey surface against a dark background."
  credit: "A glass of cola with ice and lemon, 2006, pic_p_ter, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Glass_cola.jpg"
  position: "50% 35%"
  creator: "pic_p_ter"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 23 April 1985 The Coca-Cola Company announced that it had changed the taste of Coca-Cola, the first change of the formula in 99 years. Its shares closed 2.0% lower that day, while PepsiCo's rose 3.8% and the S&P 500 rose 0.7%.

What did the best-known product failure in marketing cost the shareholders of Coca-Cola? At the worst point, on 5 July 1985, the shares stood 11.8% lower against the S&P 500 than on the day before the announcement. Six days later the old formula was back, and on 14 November 1985 the gap with the index was closed. Coca-Cola could undo the change and did so in 79 days, which in my reading is why the damage stayed this small. I follow the daily share prices of Coca-Cola, PepsiCo and the S&P 500 from 1984 to 1987, Coca-Cola's annual statements for 1985 to 1989, and the company's own account of the episode.

## Ten Weeks of New Coke Left the Shares 11.8% Behind the Index

Coca-Cola's shareholders had little to complain about before the change. Between 3 January 1984 and 22 April 1985 the shares had risen 34.2%, against 10.2% for the S&P 500. However, the company was worried about the drink itself. According to its own history, the lead of Coca-Cola over its main competitor had been slipping for 15 years in a row, and the new formula had been preferred in taste tests with nearly 200,000 consumers. The three share prices in 1985, with the last close before the announcement set to 100:

{% capture code_days %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KO", "PEP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-01-01", end_date="1987-12-31", benchmark_ticker="^GSPC")

history = toolkit.get_historical_data()
history.index = history.index.astype(str)
prices = history["Close"].loc["1984-01-03":"1987-12-31"].dropna()

# all three set to 100 on the last close before the announcement of the new formula
rebased = prices / prices.loc["1985-04-22"] * 100
year_1985 = rebased.loc["1985-01-02":"1985-12-31"]

daily_change = prices.pct_change().loc["1985-01-02":"1985-12-31"]
announcement_day = daily_change.loc["1985-04-23"]
other_days_with_such_a_fall = (daily_change["KO"] <= announcement_day["KO"]).sum() - 1

# each share against the index
relative = prices[["KO", "PEP"]].div(prices["Benchmark"], axis=0)
relative = relative / relative.loc["1985-04-22"] * 100
lowest_against_the_index = relative["KO"].loc["1985-04-22":"1985-07-11"].agg(["min", "idxmin"])

# shares traded per day, adjusted for later splits
volume = history["Volume"]["KO"]
average_volume_first_quarter = volume.loc["1985-01-02":"1985-03-29"].mean()
```
{% endcapture %}
{% include ft-chart.html id="nc-days" src="/assets/data/article-charts.json" label="Daily closing prices of Coca-Cola, PepsiCo and the S&P 500 in 1985, with 22 April 1985 set to 100" code=code_days mcp="What were the daily closing prices of Coca-Cola (KO), PepsiCo (PEP) and the S&P 500 from 2 January to 31 December 1985 when 22 April 1985 is set to 100, and how much did each change on 23 April 1985?" %}

**On 5 July 1985 Coca-Cola's shares were 6.0% below their close of 22 April, while the S&P 500 was 6.5% above it, which puts the shares 11.8% behind the index.** PepsiCo's shares had risen 16.7% in the same ten weeks.

The day of the announcement was a small part of that. A fall of 2.0% was nothing special for Coca-Cola in 1985, because the shares fell at least as much on six other days of that year. The number of shares traded was more unusual. On 25 April 1985 about 74 million shares changed hands, counted in shares as they were after the later splits, against an average of 15.6 million a day in the first quarter.

Most of the gap came afterwards. The lowest close of the period was that of 3 May, 7.4% below 22 April, and from there the shares went sideways while the index kept rising. Customers were complaining in those weeks, and by June 1985 the company was getting 1,500 calls a day on its consumer telephone line, compared with 400 a day before the change, according to its own history.

## The Gap Was Closed on 14 November 1985

The old formula returned on 11 July 1985 under the name Coca-Cola classic, 79 days after the announcement of the new one. The share price had started to move three trading days earlier. Both shares over four years, each divided by the index and, in the third tab, the same ratio up to December 2025:

{% capture code_years %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KO", "PEP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-01-01", end_date="1987-12-31", benchmark_ticker="^GSPC")

history = toolkit.get_historical_data()
history.index = history.index.astype(str)
prices = history["Close"].loc["1984-01-03":"1987-12-31"].dropna()

rebased = prices / prices.loc["1985-04-22"] * 100

# each share divided by the index: above 100 is better than the S&P 500 since 22 April 1985
relative = prices[["KO", "PEP"]].div(prices["Benchmark"], axis=0)
relative = relative / relative.loc["1985-04-22"] * 100

four_days_to_the_return = prices.loc["1985-07-11"] / prices.loc["1985-07-05"] - 1
after_the_return = relative["KO"].loc["1985-07-12":]
gap_closed_on = after_the_return[after_the_return >= 100].index[0]
ahead_of_the_index = relative.loc[["1985-12-31", "1986-12-31", "1987-12-31"]] - 100

# the third tab: the same ratio to the end of 2025, at the last close of each month, from Yahoo Finance
toolkit = Toolkit(["KO", "PEP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1984-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", enforce_source="YahooFinance")

long_prices = toolkit.get_historical_data()["Close"]
long_prices.index = long_prices.index.astype(str)

long_relative = long_prices[["KO", "PEP"]].div(long_prices["Benchmark"], axis=0)
long_relative = long_relative / long_relative.loc["1985-04-22"] * 100
month_ends = long_relative.groupby(long_relative.index.str[:7]).tail(1)
highest_month_end = month_ends["KO"].agg(["max", "idxmax"])
```
{% endcapture %}
{% include ft-chart.html id="nc-years" src="/assets/data/article-charts.json" label="Daily closing prices of Coca-Cola, PepsiCo and the S&P 500 from 1984 to 1987 with 22 April 1985 set to 100, and both share prices divided by the S&P 500 from 1984 to 1987 and to 2025" code=code_years mcp="Using Yahoo Finance as the source, what were the closing prices of Coca-Cola (KO), PepsiCo (PEP) and the S&P 500 (^GSPC) at the end of each year from 1984 to 2025 when 22 April 1985 is set to 100, and how far was Coca-Cola ahead of or behind the index at the end of 1985 and of 2025?" %}

**Coca-Cola's shares rose 11.4% in the four trading days from 8 to 11 July 1985, and on 14 November 1985 they were level with the S&P 500 again, measured from 22 April.** The rises of 10 July (3.4%) and 11 July (3.3%) were the two largest of the year for the shares, and the index moved 0.2% in those four days. The prices show when investors started buying, and I cannot tell from them what was known on which day.

However, the return did not close the gap straight away. On 11 July the shares were 1.9% behind the index, and by 10 September 1985 that had widened again to 7.9%. It took until November to close the gap, about seven months after the announcement. At the end of 1985 the shares stood 18.1% above their close of 22 April, against 16.9% for the S&P 500.

After that the episode cannot be found in the share price. At the end of 1986 Coca-Cola was 18.2% ahead of the index, measured from the day before the announcement, and PepsiCo 12.2%.

PepsiCo's line has to be read with some care, because its shares were 20.0% ahead of the index at the end of 1985 and part of that may be the customers New Coke sent its way. The price of a share carries everything else that happens at a company as well, so I use PepsiCo only as a comparison.

In the 1990s Coca-Cola's shares pulled far ahead of the index, and at the end of May 1997 the ratio in the third tab was 489, almost five times its level of the day before the announcement. Most of that lead was lost again in the years that followed. In December 2025 the ratio was 124, which puts the shares 24% ahead of the S&P 500 since 22 April 1985.

## Revenue Rose 9.7% in the Year After

The accounts are the check on the share price. If New Coke had done lasting damage, the year after it should show lower sales or a lower margin. Revenue and operating income, which is the profit before interest and tax, per year:

{% capture code_accounts %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["KO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="1989-12-31")

income = toolkit.get_income_statement()
income = income.loc[["Revenue", "Operating Income"], "1985":"1989"]

growth_1986 = income["1986"] / income["1985"] - 1
operating_margin = income.loc["Operating Income"] / income.loc["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="nc-accounts" src="/assets/data/article-charts.json" label="Revenue and operating income of The Coca-Cola Company per year, 1985 to 1989" code=code_accounts mcp="What were the revenue and the operating income of Coca-Cola (KO) in each year from 1985 to 1989, and how much did both grow in 1986?" %}

**Revenue rose 9.7% in 1986, to $8,669 million from $7,904 million in 1985, and operating income rose 9.5%, to $1,145 million from $1,045 million.** The operating margin was 13.2% in both years.

These are the accounts of a whole group, and that limits what they say. In 1985 Coca-Cola also owned bottlers and an entertainment business, and both left the consolidated accounts in the two years that followed. The accounts cannot show the sales of the drink by itself, but they do show that the revenue and the profit of the group as a whole kept growing in 1986. That is a very different position from [Apple in 1997, which had to halve its costs after a loss of $1,045 million](/articles/apple-turnaround-1997).

Why was there so little damage? My reading is that this is because the change could be undone. The old formula could be made again, the bottlers and the shelf space were in place, and the customers who had complained were the ones who wanted to buy. The cost was limited to 79 days and to the months it took investors to believe it. The data shows the timing and cannot prove the cause.

## Then and Now: Sonos Could Not Put the Old App Back

Sonos, the maker of wireless speakers, went through the same thing in 2024 with a product that could not go back on the shelf. On 7 May 2024 it released a redesigned version of the app that its customers use to control their speakers. According to its annual report, customers ran into missing features and performance problems after the launch. Sonos did not bring the old app back and repaired the new one with software updates that added features back. The share price against the S&P 500, and revenue per quarter:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SONO"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2023-01-01", end_date="2025-01-31", benchmark_ticker="^GSPC", quarterly=True)

history = toolkit.get_historical_data()
history.index = history.index.astype(str)
prices = history["Close"].loc["2024-01-02":"2025-01-13"].dropna()

# both set to 100 on the last close before the redesigned app was released
rebased = prices / prices.loc["2024-05-06"] * 100
lowest_close = rebased["SONO"].loc["2024-05-06":].agg(["min", "idxmin"])
highest_close_after_the_release = rebased["SONO"].loc["2024-05-08":].max()

# the columns are calendar quarters: 2024Q3 is the quarter to 28 September 2024
income = toolkit.get_income_statement()
revenue = income.loc["Revenue", "2023Q1":"2024Q4"]
change_on_a_year_earlier = revenue.pct_change(4)
```
{% endcapture %}
{% include ft-chart.html id="nc-then-now" src="/assets/data/article-charts.json" label="Daily closing prices of Sonos and the S&P 500 from 2 January 2024 to 13 January 2025 with 6 May 2024 set to 100, and the revenue of Sonos per calendar quarter in 2023 and 2024" code=code_then_now mcp="What were the daily closing prices of Sonos (SONO) and the S&P 500 from 2 January 2024 to 13 January 2025 when 6 May 2024 is set to 100, and what was the quarterly revenue of Sonos in 2023 and 2024?" %}

**On 13 January 2025, the day its chief executive stepped down, Sonos closed 19.5% below its level of 6 May 2024, while the S&P 500 was 12.7% above it.** At the low of 22 August 2024 the shares were down 38.0%, and in those eight months they never closed back at the level of the day before the release.

In the case of Sonos the problems do show up in the accounts. On 7 August 2024 Sonos lowered its outlook for the fiscal year because of the problems with the app. In its annual report it wrote that it believed the rollout had led to lower sales of its existing products, and that it expected costs of up to $30 million to repair the app and to support customers.

Revenue in the quarter to 28 September 2024 was $255.4 million, 16.3% lower than a year earlier, and in the quarter to 28 December 2024 it was $550.9 million, 10.1% lower. Not all of that is the app, because revenue had also fallen in the first quarter of 2024, before the release.

Coca-Cola needed 79 days to put the old product back and about seven months to close the gap in its share price. Sonos had no old product to put back, and eight months later its gap with the index was more than 30 percentage points. For a company that changes a product its customers were content with, I would therefore ask two things before reading the share price: whether the old version can be sold again, and how long that takes. Testing the new product does not answer either of them, because New Coke had won the taste tests.

### Data and method

**Source:** the daily closing prices of Coca-Cola, PepsiCo and the S&P 500 from 3 January 1984 to 31 December 1987 and of Sonos and the S&P 500 from 2 January 2024 to 13 January 2025, the annual income statements of Coca-Cola for 1985 to 1989 and the quarterly income statements of Sonos for 2023 and 2024, all from FinancialModelingPrep. The month-end closes of Coca-Cola, PepsiCo and the S&P 500 from 1984 to 2025 are from Yahoo Finance. The dates of the announcement and of the return, the taste tests, the 15 years of slipping share and the number of calls come from The Coca-Cola Company's own history of New Coke. The changes in the group come from the annual reports for 1993 of Coca-Cola Enterprises and The Coca-Cola Company, and the facts about Sonos from its filings with the Securities and Exchange Commission, all listed under Further reading.

**How the series is built:** the share prices are adjusted for later share splits and rounded to the cent, and they leave out dividends. The S&P 500 is the price index, also without dividends. Coca-Cola's statements in this dataset start in 1985. Sonos closes its fiscal year around the end of September, and its quarters are shown by calendar quarter.

**What I did to it:** the share prices of 1984 to 1987 are set to 100 on 22 April 1985, the last close before the announcement, and those of Sonos on 6 May 2024, the last close before the release of the app. A share against the index is its price divided by the S&P 500, also set to 100 on that day, and the gap is the distance of that line from 100. The operating margin is operating income divided by revenue. Changes in the quarterly revenue of Sonos are against the same quarter a year earlier.

**Limits:** one cent is 0.7% of Coca-Cola's adjusted share price of 1985, so a change of one day is known to about half a percentage point, and the figures over weeks and months to a few tenths. Without dividends the comparison with the index is slightly off for both companies, and over the four decades to 2025 a difference in dividends adds up, which the ratio doesn't show. The statements start in the year of New Coke, so there is no year before it to compare with, and they cover the whole group and not the drink. The share prices show when the gaps opened and closed. That New Coke caused them, and that the return closed them, is the obvious reading and cannot be tested with these numbers.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** The Coca-Cola Company, "[New Coke: The Most Memorable Marketing Blunder Ever?](https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever){:target="_blank"}", the company's own history of the 79 days. Coca-Cola Enterprises, "[Annual Report on Form 10-K for 1993](https://www.sec.gov/Archives/edgar/data/804055/0000950144-94-000599.txt){:target="_blank"}" (1994), for the sale of shares to the public on 21 November 1986, and The Coca-Cola Company, "[Annual Report on Form 10-K for 1993](https://www.sec.gov/Archives/edgar/data/21344/0000950144-94-000600.txt){:target="_blank"}" (1994), for the transfer of the entertainment business under the agreement of 1 October 1987. Sonos, "[Annual Report on Form 10-K for the fiscal year ended September 28, 2024](https://www.sec.gov/Archives/edgar/data/1314727/000131472724000026/sono-20240928.htm){:target="_blank"}" (November 2024), with the redesign of the app, the lower sales and the costs of up to $30 million, next to its press releases of [7 May 2024](https://www.sec.gov/Archives/edgar/data/1314727/000131472724000007/final2q24earningspressrele.htm){:target="_blank"}, [7 August 2024](https://www.sec.gov/Archives/edgar/data/1314727/000131472724000015/final3q24earningspressrele.htm){:target="_blank"} and [13 January 2025](https://www.sec.gov/Archives/edgar/data/1314727/000131472725000003/exhibit991finalsonosannoun.htm){:target="_blank"}.

{% include ft-charts-script.html %}
