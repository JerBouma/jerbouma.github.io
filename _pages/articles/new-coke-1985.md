---
title: "New Coke 1985: Coca-Cola Shares Lagged 12%, Then Recovered"
seo_title: "New Coke 1985: What It Did to Coca-Cola's Share Price"
date: 2027-02-23 15:00:00 +0100
last_modified_at: 2027-02-23
permalink: /articles/new-coke-1985
excerpt: "In 1985 Coca-Cola replaced the drink that Americans had grown up with, and they wanted it back. What happened to the company and its shares, and why a similar mistake was harder to undo for Sonos."
description: "New Coke in 1985 in numbers: Coca-Cola's shares fell 2.0% on the announcement, lagged the S&P 500 by 11.8% after ten weeks and had closed the gap by November."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In the spring of 1985 Coca-Cola changed the taste of the most famous soft drink in the world. It had let a great many people try the new one first, and still the reaction came as a surprise."
cover:
  image: /assets/images/articles/new-coke-1985/cover.jpg
  alt: "A glass of dark cola seen from above, filled to the rim with ice cubes and two slices of lemon, on a grey surface against a dark background."
  credit: "A glass of cola with ice and lemon, 2006, pic_p_ter, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Glass_cola.jpg"
  position: "50% 35%"
  creator: "pic_p_ter"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In April 1985 the chairman of Coca-Cola, Roberto Goizueta, stood before the press in New York and announced that the company had changed the taste of its drink. The recipe had been [left alone for 99 years](https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever){:target="_blank"}. Goizueta called the new version "[bolder](https://time.com/3950205/new-coke-history-america/){:target="_blank"}" and "rounder", and the change itself "[the surest move ever made](https://www.ajc.com/news/business/coca-cola-made-its-biggest-flub-40-years-ago-new-coke/LVY627A4YFBWNK3O5LZK3JGRBE){:target="_blank"}".

Before the summer was halfway, the old drink was on its way back. New Coke is usually told as a story about marketing. Coca-Cola also had shareholders, and this article follows what they went through in those months and what was left of it afterwards.

## Pepsi Was Winning the Taste Test

The company had a reason to be nervous. Its lead over its main competitor [had been slipping for 15 years in a row](https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever){:target="_blank"}. Since the middle of the 1970s Pepsi had been letting people taste both drinks without telling them which was which, and it advertised that [more of them picked Pepsi](https://www.ebsco.com/research-starters/history/coca-cola-introduces-new-formula){:target="_blank"}. In the supermarket, where shoppers could choose between the two, Pepsi [had already overtaken Coca-Cola](https://time.com/archive/6672094/coca-colas-big-fizzle/){:target="_blank"}.

Coca-Cola ran its own tests and found much the same, so it developed a sweeter drink and tried that on [nearly 200,000 people](https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever){:target="_blank"}. Most of them liked it better than the old one.

**The testers were never clearly told that the old Coca-Cola would disappear.**

Ira Herbert, one of the company's executives, [admitted this afterwards](https://time.com/archive/6672094/coca-colas-big-fizzle/){:target="_blank"}. People had said which of two drinks they preferred, and that is a different question from whether they were willing to give one of them up.

At Pepsi they saw the announcement as a victory. Roger Enrico, who ran the American business, placed an open letter to his employees in the newspapers under the headline "[The Other Guy Blinked](https://www.ebsco.com/research-starters/history/coca-cola-introduces-new-formula){:target="_blank"}", and they [got a day off](https://www.history.co.uk/articles/new-coke-the-cola-wars){:target="_blank"}.

## Customers Started to Hoard the Old One

Until then Coca-Cola's shareholders had little to complain about, because their shares had risen far more than the rest of the market since the start of 1984. The share prices of both companies and the S&P 500, the index of the large American companies, in 1985:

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

**Ten weeks after the announcement Coca-Cola's shares were about 12% behind the index.**

The day of the announcement itself was nothing special, as the shares had days like that more often. The gap grew in the weeks after it, when the market kept rising and Coca-Cola did not. PepsiCo's shares did very well in the same weeks. Part of that may be the customers New Coke sent its way, although a share price carries everything else that happens at a company as well.

Meanwhile the company's telephones kept ringing. By June it received [1,500 calls a day](https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever){:target="_blank"}, several times the usual number, and one letter was addressed to "Chief Dodo, The Coca-Cola Company". A woman wrote to the bottler in Roanoke, Virginia, that there were only two things in her life, [God and Coca-Cola](https://time.com/archive/6672094/coca-colas-big-fizzle/){:target="_blank"}, and that one of them had now been taken away from her. People filled their basements with the old drink, and some [rented vans](https://www.ebsco.com/research-starters/history/coca-cola-introduces-new-formula){:target="_blank"} to carry it home.

In Seattle a retired real estate investor, Gay Mullins, set up the Old Cola Drinkers of America, with buttons, T-shirts and a telephone line of its own. He also threatened to go to court. In two blind tests he [turned out to prefer the new one](https://time.com/archive/6672094/coca-colas-big-fizzle/){:target="_blank"}, which suggests that the protest had little to do with the taste itself.

## A Soap Opera Was Interrupted for the News

The people who noticed the anger most were the bottlers, the local companies that put the drink in bottles and sold it to shops. They [complained to Brian Dyson](https://time.com/archive/6672094/coca-colas-big-fizzle/){:target="_blank"}, who ran Coca-Cola in the United States. He took it to Donald Keough, the company's president, and Keough and Goizueta decided to bring the old drink back.

On a Wednesday afternoon in July the television channel ABC [broke into the soap opera General Hospital](https://time.com/3950205/new-coke-history-america/){:target="_blank"} to report it. In the Senate, David Pryor of Arkansas spoke of "[a very meaningful moment in the history of America](https://time.com/archive/6672094/coca-colas-big-fizzle/){:target="_blank"}". A day later the company confirmed it at a press conference, where Keough said that all its research had missed the "[deep and abiding emotional attachment](https://time.com/3950205/new-coke-history-america/){:target="_blank"}" people had to the original. The share prices over a longer period, and both shares divided by the index in the second and third tabs:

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

**In the four trading days up to that press conference Coca-Cola's shares rose by more than a tenth.**

The rise had started two days before the broadcast. Investors may have heard something or may have guessed it, and the prices can't tell which of the two it was. It also wasn't the end of it, because the shares slipped back again during the summer. It took until November before they had caught up with the index, about seven months after the announcement.

Some people suspected that the whole thing had been planned to make everyone love the old drink again. Keough's answer was that the company was "[not that dumb](https://www.ebsco.com/research-starters/history/coca-cola-introduces-new-formula){:target="_blank"}" and also "not that smart".

In the years after, New Coke can no longer be found in the share price. The shares pulled far ahead of the index in the 1990s and lost most of that lead again later on. In December 2025 they were 24% ahead of the S&P 500, measured from the day before the announcement in 1985.

## The Old Drink Came Back Under a New Name

For a while the two were sold next to each other, the original as Coca-Cola Classic. Sales had [started to fall in June](https://www.ebsco.com/research-starters/history/coca-cola-introduces-new-formula){:target="_blank"}, but with both on the shelf the company went on to sell more than it had before the change. New Coke was later renamed Coke II and [disappeared in the early 2000s](https://www.ajc.com/news/business/coca-cola-made-its-biggest-flub-40-years-ago-new-coke/LVY627A4YFBWNK3O5LZK3JGRBE){:target="_blank"}. If the episode had done lasting damage, the year after should show it in the accounts. Revenue and operating income, which is the profit before interest and tax, per year:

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

**In 1986, the first full year after New Coke, revenue and operating income both grew by almost 10%.**

That is the growth of a whole group, and Coca-Cola was more than one drink. It also owned bottlers and an entertainment business at the time, and both [left](https://www.sec.gov/Archives/edgar/data/804055/0000950144-94-000599.txt){:target="_blank"} the [accounts](https://www.sec.gov/Archives/edgar/data/21344/0000950144-94-000600.txt){:target="_blank"} in the next two years, which is why revenue drops in 1987. How the drink itself sold can't be read from these figures. They do show that the group kept growing in the year after, in contrast to [Apple in 1997](/articles/apple-turnaround-1997), which had to halve its costs after a heavy loss.

Why was there so little damage? My reading is that this is because the change could be undone. The company had the recipe, the bottlers and the space in the shops, and the people who were angry were the ones who wanted to buy. The figures fit that explanation, but they don't prove it.

## Then and Now: Sonos Could Not Put the Old App Back

In May 2024 Sonos, the maker of wireless speakers, released [a completely new version of its app](https://www.sec.gov/Archives/edgar/data/1314727/000131472724000007/final2q24earningspressrele.htm){:target="_blank"}. Its customers need that app to control the speakers they have at home. After the launch they ran into [missing features and performance problems](https://www.sec.gov/Archives/edgar/data/1314727/000131472724000026/sono-20240928.htm){:target="_blank"}, and like the Coca-Cola drinkers some of them asked for the old one back.

The chief executive, Patrick Spence, had hoped to give it to them. However, the app works together with software on the speakers and on the company's own servers, and that had changed too. After testing it, he wrote that bringing the old app back "[would make the problems worse, not better](https://www.macrumors.com/2024/08/20/sonos-not-rereleasing-old-app/){:target="_blank"}". So Sonos had to repair the new one, update by update. Its share price against the S&P 500, and its revenue per quarter in the second tab:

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

**Eight months after the release Sonos's shares were about a fifth lower, while the market had gone up.**

On the day of that closing price [Spence stepped down](https://www.sec.gov/Archives/edgar/data/1314727/000131472725000003/exhibit991finalsonosannoun.htm){:target="_blank"}. In those eight months the shares never got back to where they had been on the eve of the release.

With Sonos the problems did reach the accounts. The company [lowered its expectations for the year](https://www.sec.gov/Archives/edgar/data/1314727/000131472724000015/final3q24earningspressrele.htm){:target="_blank"} because of the app, and expected [up to $30 million in costs](https://www.sec.gov/Archives/edgar/data/1314727/000131472724000026/sono-20240928.htm){:target="_blank"} to repair it and to help customers. Revenue in the second half of 2024 was lower than a year earlier as well. Some of that was already going on, because sales had also been falling before the new app came out.

When a company replaces something its customers were content with, I would therefore first ask whether the old version can come back, and how long that would take. A good test result doesn't answer that, as New Coke shows. These are two very different companies, so I would not make it a rule.

### Data and method

**Source:** the daily closing prices of Coca-Cola, PepsiCo and the S&P 500 from 3 January 1984 to 31 December 1987 and of Sonos and the S&P 500 from 2 January 2024 to 13 January 2025, the annual income statements of Coca-Cola for 1985 to 1989 and the quarterly income statements of Sonos for 2023 and 2024, all from FinancialModelingPrep. The month-end closes of Coca-Cola, PepsiCo and the S&P 500 from 1984 to 2025 are from Yahoo Finance. The dates of the announcement and of the return, the taste tests, the 15 years of slipping share and the number of calls come from The Coca-Cola Company's own history of New Coke. The changes in the group come from the annual reports for 1993 of Coca-Cola Enterprises and The Coca-Cola Company, and the facts about Sonos from its filings with the Securities and Exchange Commission, all listed under Further reading. The rest of the story, such as the protest, the role of the bottlers and the way the news came out, comes from *Time*, EBSCO, the *Atlanta Journal-Constitution* and the other sources linked in the text.

**How the series is built:** the share prices are adjusted for later share splits and rounded to the cent, and they leave out dividends. The S&P 500 is the price index, also without dividends. Coca-Cola's statements in this dataset start in 1985. Sonos closes its fiscal year around the end of September, and its quarters are shown by calendar quarter.

**What I did to it:** the share prices of 1984 to 1987 are set to 100 on 22 April 1985, the last close before the announcement, and those of Sonos on 6 May 2024, the last close before the release of the app. A share against the index is its price divided by the S&P 500, also set to 100 on that day, and the gap is the distance of that line from 100. The operating margin is operating income divided by revenue. Changes in the quarterly revenue of Sonos are against the same quarter a year earlier.

**Limits:** one cent is 0.7% of Coca-Cola's adjusted share price of 1985, so a change of one day is known to about half a percentage point, and the figures over weeks and months to a few tenths. Without dividends the comparison with the index is slightly off for both companies, and over the four decades to 2025 a difference in dividends adds up, which the ratio doesn't show. The statements start in the year of New Coke, so there is no year before it to compare with, and they cover the whole group and not the drink. The share prices show when the gaps opened and closed. That New Coke caused them, and that the return closed them, is the obvious reading and cannot be tested with these numbers.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** The Coca-Cola Company, "[New Coke: The Most Memorable Marketing Blunder Ever?](https://www.coca-colacompany.com/about-us/history/new-coke-the-most-memorable-marketing-blunder-ever){:target="_blank"}", the company's own history of the 79 days. Coca-Cola Enterprises, "[Annual Report on Form 10-K for 1993](https://www.sec.gov/Archives/edgar/data/804055/0000950144-94-000599.txt){:target="_blank"}" (1994), for the sale of shares to the public on 21 November 1986, and The Coca-Cola Company, "[Annual Report on Form 10-K for 1993](https://www.sec.gov/Archives/edgar/data/21344/0000950144-94-000600.txt){:target="_blank"}" (1994), for the transfer of the entertainment business under the agreement of 1 October 1987. Sonos, "[Annual Report on Form 10-K for the fiscal year ended September 28, 2024](https://www.sec.gov/Archives/edgar/data/1314727/000131472724000026/sono-20240928.htm){:target="_blank"}" (November 2024), with the redesign of the app, the lower sales and the costs of up to $30 million, next to its press releases of [7 May 2024](https://www.sec.gov/Archives/edgar/data/1314727/000131472724000007/final2q24earningspressrele.htm){:target="_blank"}, [7 August 2024](https://www.sec.gov/Archives/edgar/data/1314727/000131472724000015/final3q24earningspressrele.htm){:target="_blank"} and [13 January 2025](https://www.sec.gov/Archives/edgar/data/1314727/000131472725000003/exhibit991finalsonosannoun.htm){:target="_blank"}.

{% include ft-charts-script.html %}
