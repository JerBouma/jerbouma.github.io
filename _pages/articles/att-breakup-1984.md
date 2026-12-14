---
title: "AT&T Breakup 1984: Two Baby Bells Tripled in Six Years"
seo_title: "AT&T Breakup 1984: What the Baby Bells Did for Shareholders"
date: 2027-03-09 15:00:00 +0100
last_modified_at: 2027-03-09
permalink: /articles/att-breakup-1984
excerpt: "When the American telephone monopoly was broken up on New Year's Day 1984, Wall Street thought the local companies were the leftovers. Two of them more than tripled in price within six years."
description: "The AT&T breakup of 1984 in numbers: two Baby Bells rose 225% and 241% in six years against 114% for the S&P 500, as the P/E went from 8.5 to 17.5."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "When the American telephone monopoly was split up, the old name and the long-distance lines went one way and the local telephone companies went the other."
cover:
  image: /assets/images/articles/att-breakup-1984/cover.jpg
  alt: "A beige Western Electric Model 500 desk telephone with a rotary dial and a coiled cord, seen from above on a grey carpet."
  credit: "A Western Electric Model 500 dial telephone, ProhibitOnions, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:WE500dialphone.jpg"
  position: "50% 50%"
  creator: "ProhibitOnions"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At midnight on New Year's Eve 1983, Charles Brown, the chairman of AT&T, [raised a glass](https://content.time.com/time/subscriber/article/0,33009,921500-1,00.html){:target="_blank"} at his holiday home in Florida to the men and women of the Bell System. At that moment it ceased to exist. The company Americans knew as Ma Bell had run most of the country's telephone service for over a century, from the cables between the cities to the telephones that people rented for their homes, and it was now eight separate companies. The telephones worked on New Year's Day as they had the day before.

For every ten AT&T shares they owned, shareholders [received one share](https://investors.att.com/stockholder-services/cost-basis-guide/worksheet/att-corp){:target="_blank"} in each of seven new regional telephone companies, soon called the Baby Bells. AT&T had been [a share for widows and orphans](https://memorial.bellsystem.com/decisiontodivest.html){:target="_blank"}, something to give to a new graduate or a newborn, and now its owners had to decide which pieces to keep. This is the story of how it came to that, and of two of those seven, Southwestern Bell and Bell Atlantic.

## A Call to a Ski Lodge Ended Ma Bell

AT&T was the [largest employer in the United States](https://static.case.law/f-supp/552/html/0131-01.html){:target="_blank"} after the federal government, and for a long time Washington had accepted its monopoly in return for supervision. That changed when smaller companies such as MCI wanted to sell long-distance calls too. They needed AT&T's local lines to reach their customers, and they complained that AT&T kept them out. In 1974 the Department of Justice agreed and went to court.

The trial started in 1981 before Harold Greene, a federal judge in Washington. Halfway through he wrote that the government's evidence [showed violations of the antitrust laws](https://memorial.bellsystem.com/decisiontodivest.html){:target="_blank"} over a long period, and AT&T's lawyers feared that they would lose. Brown also had a reason of his own to settle. An older agreement with the government kept AT&T out of the computer business, although the transistor had come from its own Bell Laboratories, and a settlement could set the company free.

Over the Christmas holidays his lawyers negotiated in secret with William Baxter, the law professor who ran the antitrust division. The talks got stuck and Baxter went skiing in Utah. On the evening after New Year's Day Brown [called him at the lodge](https://memorial.bellsystem.com/decisiontodivest.html){:target="_blank"} with a compromise.

**Six days later AT&T announced that it would give up all of its local telephone companies.**

Judge Greene still had to approve it, and he had the local companies' customers in mind. He [insisted that they could keep the Yellow Pages](https://static.case.law/f-supp/552/html/0131-01.html){:target="_blank"}, because the advertising in those telephone books helped to pay for cheap local calls.

## The Local Companies Looked Like the Leftovers

For the public it was mostly confusing. In Chicago people [queued to hand in their telephones](https://content.time.com/time/subscriber/article/0,33009,921500-2,00.html){:target="_blank"} in the last days of the old system, before the local company stopped supplying them, and in a building that AT&T had to share with one of the regional companies a wall went up in the cafeteria to separate the two. "Everybody is confused," [an analyst told TIME magazine](https://content.time.com/time/subscriber/article/0,33009,921500-1,00.html){:target="_blank"}, himself included.

Wall Street thought it at least knew who had won. AT&T kept the long-distance network, the factories and the laboratories. The regional companies got the wires to people's homes, with state regulators watching their prices, and they were barred from long distance, from making equipment and from information services. One fund manager [remembered the general opinion](https://www.sec.gov/Archives/edgar/data/0000050013/000005001399000010/0000050013-99-000010.txt){:target="_blank"}: AT&T had taken the best part, and the Baby Bells "were just junk". Everyone already had a telephone, so where would the growth come from? The two regional shares and the S&P 500, the index of large American companies, up to the end of 1989:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# T is the former Southwestern Bell and VZ the former Bell Atlantic
toolkit = Toolkit(["T", "VZ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1983-11-01", end_date="1996-12-31", benchmark_ticker="^GSPC")

history = toolkit.get_historical_data()
history.index = history.index.astype(str)
prices = history["Close"].loc["1983-11-21":"1989-12-29"].dropna()

# all three set to 100 on the last close before the breakup took effect
rebased = prices / prices.loc["1983-12-30"] * 100
six_years = prices.loc["1989-12-29"] / prices.loc["1983-12-30"] - 1

# each share divided by the index: above 100 is better than the S&P 500 since 30 December 1983
relative = prices[["T", "VZ"]].div(prices["Benchmark"], axis=0)
relative = relative / relative.loc["1983-12-30"] * 100

year_ends = prices.groupby(prices.index.str[:4]).last()
change_per_year = year_ends.pct_change()
change_on_19_october_1987 = prices.pct_change().loc["1987-10-19"]
```
{% endcapture %}
{% include ft-chart.html id="att-shares" src="/assets/data/article-charts.json" label="Daily closing prices of Southwestern Bell, Bell Atlantic and the S&P 500 from 21 November 1983 to 29 December 1989 with 30 December 1983 set to 100, and both share prices divided by the S&P 500" code=code_shares mcp="What were the daily closing prices of AT&T (T, the former Southwestern Bell), Verizon (VZ, the former Bell Atlantic) and the S&P 500 from 21 November 1983 to 29 December 1989 when 30 December 1983 is set to 100, and how much did each rise over those six years?" %}

**In six years both shares more than tripled, while the index roughly doubled.**

They were ahead from the start. In 1984, a year in which the index hardly moved, each of them gained more than a fifth. Next to that they held up better on [Black Monday in October 1987](/articles/black-monday-1987), the worst single day the American stock market has had. Southwestern Bell lost about half as much as the index that day.

## Investors Changed Their Mind About a Dull Business

A share can rise because the company earns more, or because investors pay more for the same earnings. The price-to-earnings ratio, the share price divided by the yearly profit per share, tells the two apart. The ratio and the profit per share:

{% capture code_multiple %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["T", "VZ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1983-11-01", end_date="1996-12-31", benchmark_ticker="^GSPC")

income = toolkit.get_income_statement()
earnings_per_share = income.xs("EPS Diluted", level=1).loc[:, "1985":"1992"].T
earnings_per_share.index = earnings_per_share.index.astype(str)
growth_1985_to_1989 = earnings_per_share.loc["1989"] / earnings_per_share.loc["1985"] - 1

history = toolkit.get_historical_data()
history.index = history.index.astype(str)
prices = history["Close"].dropna()
price_change = prices.loc["1989-12-29"] / prices.loc["1985-12-31"] - 1

# the closing price at the end of the year divided by the diluted earnings per share of that year
year_end_prices = prices[["T", "VZ"]].groupby(prices.index.str[:4]).last().loc["1985":"1992"]
price_to_earnings = year_end_prices / earnings_per_share

# the earnings yield next to the yield on a 10-year Treasury bond
earnings_yield = 1 / price_to_earnings
treasury = toolkit.get_treasury_data()
treasury.index = treasury.index.astype(str)
ten_year_yield = treasury["Close"]["10 Year"].loc[["1985-12-31", "1989-12-29"]]
```
{% endcapture %}
{% include ft-chart.html id="att-multiple" src="/assets/data/article-charts.json" label="Price-to-earnings ratio at the end of each year and diluted earnings per share of Southwestern Bell and Bell Atlantic, 1985 to 1992" code=code_multiple mcp="What were the price-to-earnings ratio and the diluted earnings per share of AT&T (T, the former Southwestern Bell) and Verizon (VZ, the former Bell Atlantic) in each year from 1985 to 1992?" %}

**Nearly all of the gain between 1985 and 1989 came from investors who paid twice as much for each dollar of profit.**

Southwestern Bell earned only about 8% more per share in 1989 than four years earlier, and Bell Atlantic no more at all. The new companies [surprised most observers](https://www.csmonitor.com/1985/0403/grhc.html){:target="_blank"} in their first year: they cut costs and staff, earned more than analysts expected and started to buy other businesses, from computer maintenance to equipment leasing. One analyst complained in 1985 that they wanted to lose the widows and orphans and be growth shares instead. They bought so eagerly that Judge Greene put a limit on their revenue from new businesses.

They had also been allowed into mobile telephones, at the time an expensive product that few people had. It [grew faster than many on Wall Street had expected](https://www.sec.gov/Archives/edgar/data/0000050013/000005001399000010/0000050013-99-000010.txt){:target="_blank"}. Falling interest rates helped as well. They had come down from [the peak of 1981](/articles/highest-interest-rates-in-us-history), when the central bank was fighting inflation, and that makes a steady dividend more attractive. The fall in rates after 1985 was small next to the change in the ratio, though, so I think most of it was a change of mind. The figures show when it happened. They can't prove why.

## Underneath It Was Still a Telephone Company

The daily work had not changed much. In 1985 the regulated telephone service still brought in [about 95% of the revenue](https://www.csmonitor.com/1985/0403/grhc.html){:target="_blank"} of the seven companies, and every increase in the monthly bill had to be defended before a state commission. That was a sensitive subject. Expensive long-distance calls had always helped to pay for cheap local ones, and with the two split up somebody had to make up the difference. "January 1 was the operation," said [the head of the Massachusetts regulator](https://content.time.com/time/subscriber/article/0,33009,921500-3,00.html){:target="_blank"}. "After that we go into intensive care." Revenue and profit per year:

{% capture code_accounts %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["T", "VZ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="1992-12-31")

income = toolkit.get_income_statement()
revenue = income.xs("Revenue", level=1).loc[:, "1985":"1992"]
net_income = income.xs("Net Income", level=1).loc[:, "1985":"1992"]

growth_per_year = (revenue["1992"] / revenue["1985"]) ** (1 / 7) - 1
net_margin = net_income / revenue
```
{% endcapture %}
{% include ft-chart.html id="att-accounts" src="/assets/data/article-charts.json" label="Revenue and net income of Southwestern Bell and Bell Atlantic per year, 1985 to 1992" code=code_accounts mcp="What were the revenue and the net income of AT&T (T, the former Southwestern Bell) and Verizon (VZ, the former Bell Atlantic) in each year from 1985 to 1992, and how much did revenue grow per year?" %}

**Revenue grew by between 3% and 5% a year, about what you would expect from a utility.**

The profits were high and steady, and that is what made these companies a comfortable investment.

## The Child Bought the Parent

After 1989 the ratio stopped rising, and from then on the shares depended on those slow profits. Both shares measured against the index, for the years in which the court's rules applied and up to December 2025:

{% capture code_decree %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["T", "VZ"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1983-11-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

history = toolkit.get_historical_data()
history.index = history.index.astype(str)
all_prices = history["Close"].loc["1983-11-21":"2025-12-31"].dropna()

# each share divided by the index: above 100 is better than the S&P 500 since 30 December 1983
all_relative = all_prices[["T", "VZ"]].div(all_prices["Benchmark"], axis=0)
all_relative = all_relative / all_relative.loc["1983-12-30"] * 100
month_ends = all_relative.groupby(all_relative.index.str[:7]).last()
times_1983 = all_prices.loc["2025-12-31"] / all_prices.loc["1983-12-30"]
last_month_ahead = month_ends.apply(lambda share: share[share >= 100].index[-1])

# the first tab ends on the day the decree was replaced
prices = all_prices.loc[:"1996-02-08"]
relative = all_relative.loc[:"1996-02-08"]

first_six_years = prices.loc["1989-12-29"] / prices.loc["1983-12-30"] - 1
after_1989 = prices.loc["1996-02-08"] / prices.loc["1989-12-29"] - 1
```
{% endcapture %}
{% include ft-chart.html id="att-decree" src="/assets/data/article-charts.json" label="Closing prices of Southwestern Bell and Bell Atlantic divided by the S&P 500, 1983 to 1996 and 1983 to 2025, with 30 December 1983 set to 100" code=code_decree mcp="How did the share prices of AT&T (T, the former Southwestern Bell) and Verizon (VZ, the former Bell Atlantic) do against the S&P 500 from 30 December 1983 to 31 December 2025, where did they stand on 8 February 1996, and how much of the difference was made before the end of 1989?" %}

**Southwestern Bell kept the lead it had built until 1996, and Bell Atlantic gave most of it back.**

People who had simply left everything as it was still had little to complain about. A newspaper calculated in 1996 that somebody who kept the old AT&T share and all seven children had [done a little better than the index](https://www.spokesman.com/stories/1996/may/25/att-rewards-steady-investors-shares-held-since/){:target="_blank"}, dividends included. Hundreds of thousands of people had done so, deliberately or not, and one of them mostly complained about the pile of mail from all those companies.

In February of that year Congress [replaced the court's rules with a new law](https://www.govinfo.gov/content/pkg/PLAW-104publ104/html/PLAW-104publ104.htm){:target="_blank"}, which opened a way for the regional companies into long distance. They started to buy each other. Bell Atlantic [became Verizon](https://www.verizon.com/about/our-company/history-and-timeline){:target="_blank"} in 2000. Southwestern Bell had changed its name to SBC, and in 2005 it bought [its former parent](https://www.cbsnews.com/news/sbc-buying-att-for-16b/){:target="_blank"}, by then the smaller of the two, and took over the famous name. So the company called AT&T since then is one of the leftovers of 1984. The long-distance network, the part that everybody had wanted, ended up as a part of it.

Verizon fell behind the index in 2001, after the internet bubble had burst, and AT&T in 2009, when the rest of the market started to recover from the financial crisis. Neither caught up again. In December 2025 AT&T stood at almost seven times its price on the eve of the breakup and the S&P 500 at more than forty times. Dividends are left out here, and they were a large part of what these two companies paid their owners, so the real gap is smaller.

## Then and Now: PayPal Was the Favourite From the Start

Thirty years later the auction site eBay owned the payment company PayPal, which was growing faster than its parent. In 2014 the investor Carl Icahn [demanded that the two be separated](https://www.cnbc.com/2014/09/30/ebay-and-paypal-to-split-into-two-separately-traded-companies.html){:target="_blank"}. John Donahoe, who led eBay, fought him off and then came to the same conclusion a few months later, because the market for payments was changing so quickly. In July 2015 every eBay shareholder [received one PayPal share](https://www.ebayinc.com/stories/news/ebay-inc-board-approves-completion-of-ebay-and-paypal-separation/){:target="_blank"} for each eBay share, and from the first day the market valued PayPal more highly than eBay itself. The shares of both, and PayPal's ratio and profit per share:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["EBAY", "PYPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2015-01-01", end_date="2022-12-31", benchmark_ticker="^GSPC")

history = toolkit.get_historical_data()
history.index = history.index.astype(str)
prices = history["Close"].loc["2015-07-06":"2022-12-30"].dropna()

# all three set to 100 on the day eBay distributed the PayPal shares
rebased = prices / prices.loc["2015-07-17"] * 100
paypal_share_of_the_two = prices.loc["2015-07-17", "PYPL"] / prices.loc["2015-07-17", ["PYPL", "EBAY"]].sum()
highest_close = rebased["PYPL"].agg(["max", "idxmax"])

income = toolkit.get_income_statement()
earnings_per_share = income.loc[("PYPL", "EPS Diluted"), "2015":"2022"]
earnings_per_share.index = earnings_per_share.index.astype(str)

# the closing price at the end of the year divided by the diluted earnings per share of that year
year_end_prices = prices["PYPL"].groupby(prices.index.str[:4]).last()
price_to_earnings = year_end_prices / earnings_per_share
```
{% endcapture %}
{% include ft-chart.html id="att-then-now" src="/assets/data/article-charts.json" label="Daily closing prices of PayPal, eBay and the S&P 500 from 6 July 2015 to 30 December 2022 with 17 July 2015 set to 100, and PayPal's price-to-earnings ratio and diluted earnings per share for 2015 to 2022" code=code_then_now mcp="What were the daily closing prices of PayPal (PYPL), eBay (EBAY) and the S&P 500 from 6 July 2015 to 30 December 2022 when 17 July 2015 is set to 100, and what were PayPal's price-to-earnings ratio and diluted earnings per share in each year from 2015 to 2022?" %}

**By the end of 2022 PayPal's profit per share had doubled, and its price-to-earnings ratio was back where it had started.**

In between lay the pandemic. People who were stuck at home bought online, [millions of them opened a PayPal account](https://www.cnbc.com/2020/08/13/the-pandemic-has-made-paypal-more-relevant-than-ever-before-ceo-says.html){:target="_blank"}, and by the summer of 2021 the share was worth eight times as much as on the day of the split. Early in 2022 the company [gave up its target for new accounts](https://www.fool.com/investing/2022/02/08/426-million-reasons-to-love-paypal-stock-right-now/){:target="_blank"}, and the share lost a quarter of its value in a day.

After a breakup I would therefore look at the profit per share next to the price. When only the price goes up, other investors have changed their opinion. At the Baby Bells the new opinion lasted for years, and at PayPal it was gone within two.

### Data and method

**Source:** the daily closing prices of Southwestern Bell (ticker T), Bell Atlantic (ticker VZ) and the S&P 500 from 21 November 1983 to 31 December 2025, and of PayPal, eBay and the S&P 500 from 6 July 2015 to 30 December 2022, the annual income statements of the two telephone companies for 1985 to 1992 and of PayPal for 2015 to 2022, and the 10-year Treasury yield, all from FinancialModelingPrep. The size of the Bell System and the division of the business come from the opinion of the District Court for the District of Columbia of 11 August 1982. The story of the settlement comes from IEEE Spectrum, and that of the first months from TIME and The Christian Science Monitor. The distribution of the shares and the dates of the later mergers come from the investor pages of AT&T and Verizon, and the end of the decree from the Telecommunications Act of 1996. The terms of the PayPal distribution come from eBay's press release of 26 June 2015. All are linked in the text or listed under Further reading.

**How the series is built:** the share prices are adjusted for later share splits and spin-offs and leave out dividends, and the S&P 500 is the price index. The prices of the regional shares start on 21 November 1983, six weeks before the breakup took effect. The statements in this dataset start in 1985. The ticker T belongs to the former Southwestern Bell and VZ to the former Bell Atlantic. The AT&T that was broken up and the five other regional companies (Ameritech, BellSouth, NYNEX, Pacific Telesis and US West) were later taken over and have no prices in the dataset.

**What I did to it:** the share prices of 1983 to 2025 are set to 100 on 30 December 1983, the last close before the breakup, and those of PayPal and eBay on 17 July 2015. A share against the index is its price divided by the S&P 500, also set to 100 on that day. The chart that runs to December 2025 takes the last close of each month. The price-to-earnings ratio is the closing price at the end of the year divided by the diluted earnings per share of that year, and the earnings yield is its inverse. Growth per year is the compound rate between the first and the last year. The net margin is net income divided by revenue.

**Limits:** two of the seven regional companies are not the whole breakup, and the parent is missing, so the return of a shareholder who kept all eight shares is the newspaper's calculation of May 1996 and not mine. Without dividends the lead of the regional shares over the index is understated, because they paid more dividend than the average share in the index. For the same reason the two shares are not as far behind the index in December 2025 as the second tab shows. The multiple of 1984 cannot be calculated because the statements start in 1985, and for Southwestern Bell the revenue of 1988 in the dataset is lower than that of the years around it, which I could not check against a filing. That the higher multiple came from a changed view of the regional companies is my reading and cannot be tested with these numbers.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** United States District Court for the District of Columbia, "[United States v. American Telephone and Telegraph Co., 552 F. Supp. 131](https://static.case.law/f-supp/552/html/0131-01.html){:target="_blank"}" (11 August 1982), the opinion that approved the breakup, with the size of the Bell System and the restrictions on the regional companies. AT&T, "[Cost Basis Guide: AT&T Corp. worksheet](https://investors.att.com/stockholder-services/cost-basis-guide/worksheet/att-corp){:target="_blank"}" and "[AT&T Inc. worksheet](https://investors.att.com/stockholder-services/cost-basis-guide/worksheet/att-inc){:target="_blank"}", for the one share per ten and the acquisition of 18 November 2005. Trudy Bell, "[The Decision to Divest: Incredible or Inevitable?](https://memorial.bellsystem.com/decisiontodivest.html){:target="_blank"}" (IEEE Spectrum), on the trial and the negotiations, with interviews with the people involved. United States Congress, "[Telecommunications Act of 1996, Public Law 104-104](https://www.govinfo.gov/content/pkg/PLAW-104publ104/html/PLAW-104publ104.htm){:target="_blank"}" (8 February 1996), section 601 on the AT&T consent decree. Verizon, "[History and Timeline](https://www.verizon.com/about/our-company/history-and-timeline){:target="_blank"}", for 30 June 2000, and eBay, "[eBay Inc. Board Approves Completion of eBay and PayPal Separation](https://www.ebayinc.com/stories/news/ebay-inc-board-approves-completion-of-ebay-and-paypal-separation/){:target="_blank"}" (26 June 2015).

{% include ft-charts-script.html %}
