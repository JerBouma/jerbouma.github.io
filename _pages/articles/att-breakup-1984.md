---
title: "AT&T Breakup 1984: Two Baby Bells Tripled in Six Years"
seo_title: "AT&T Breakup 1984: What the Baby Bells Did for Shareholders"
date: 2027-03-09 15:00:00 +0100
last_modified_at: 2027-03-09
permalink: /articles/att-breakup-1984
excerpt: "Six years after the AT&T breakup of 1 January 1984, the shares of Southwestern Bell had risen 225% and those of Bell Atlantic 241%, against 114% for the S&P 500. Earnings per share hardly grew. The price-to-earnings ratio went from 8.5 to 17.5."
description: "The AT&T breakup of 1984 in numbers: two Baby Bells rose 225% and 241% in six years against 114% for the S&P 500, as the P/E went from 8.5 to 17.5."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "The regional telephone companies got the local lines, which was the slow part of the Bell System. For six years their shares beat the index, and the business had little to do with it."
key_points:
  - "From 30 December 1983 to 29 December 1989 the shares of Southwestern Bell rose 225% and those of Bell Atlantic 241%, without dividends, against 114% for the S&P 500."
  - "Between the end of 1985 and the end of 1989 Southwestern Bell's earnings per share rose 8.3% and its price-to-earnings ratio went from 8.5 to 17.5. Revenue grew 3.4% a year from 1985 to 1992."
  - "After 1989 the lead stopped growing: to 8 February 1996, the day the decree was replaced, Southwestern Bell rose 85.1% and the S&P 500 85.7%, and Bell Atlantic 29.2%."
cover:
  image: /assets/images/articles/att-breakup-1984/cover.jpg
  alt: "A beige Western Electric Model 500 desk telephone with a rotary dial and a coiled cord, seen from above on a grey carpet."
  credit: "A Western Electric Model 500 dial telephone, ProhibitOnions, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:WE500dialphone.jpg"
  position: "50% 50%"
  creator: "ProhibitOnions"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 1 January 1984 the American Telephone and Telegraph Company gave its shareholders one share in each of seven new regional telephone companies for every ten AT&T shares they owned. Six years later the shares of two of those companies, Southwestern Bell and Bell Atlantic, had risen 225% and 241%, against 114% for the S&P 500.

What did the breakup of AT&T do for the shareholders who kept the regional companies, soon known as the Baby Bells? In the first six years their shares more than tripled, and very little of that came from the business. Between the end of 1985 and the end of 1989 Southwestern Bell's earnings per share rose 8.3%, while the price investors paid for a dollar of those earnings doubled. A breakup lets the market value each part by itself, and that new valuation can matter more to the shareholder than what the business does afterwards. I follow the daily share prices of Southwestern Bell and Bell Atlantic against the S&P 500 from 21 November 1983 to 8 February 1996 and their annual statements for 1985 to 1992. Of the eight companies that came out of the breakup, these are the two with prices and statements in the data.

## Two Regional Shares More Than Tripled in Six Years

The company that was broken up was the largest employer in the United States after the federal government. According to the court that approved the breakup, the Bell System had revenue of more than $50 billion in 1980, almost 2% of the country's gross national product, and employed over one million people. On 8 January 1982 AT&T and the Department of Justice proposed to settle an antitrust case that had run since 1974 by separating the local telephone service of AT&T's 22 operating companies from the rest. On 11 August 1982 the court wrote that it would approve the settlement with a number of changes, and the decree was entered on 24 August 1982.

The split followed the type of business. The regional companies got the local lines and the right to connect their customers to long-distance carriers. They were not allowed to carry long-distance calls themselves, to make telephone equipment or to offer information services. AT&T kept the long-distance network, the equipment maker Western Electric and Bell Laboratories. AT&T's own guide for the tax cost of these shares shows how the value was divided: 28.5% of a shareholder's cost stayed with AT&T and 71.5% went to the seven regional companies, of which 9.49% to Southwestern Bell.

The two regional shares and the S&P 500, with the last close before the breakup set to 100:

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

**On 29 December 1989 Southwestern Bell stood at 325.5 and Bell Atlantic at 341.0, against 214.3 for the S&P 500, all without dividends.** Measured against the index, the two shares were 52% and 59% ahead after six years.

A good part of the lead came at once. In 1984 Southwestern Bell rose 20.2% and Bell Atlantic 23.2%, in a year in which the S&P 500 rose 1.4%. Investors paid more for the regional companies within months of being able to buy them separately.

The shares also fell less when the market fell. On 19 October 1987, the day [the S&P 500 lost 20.5%](/articles/black-monday-1987), Southwestern Bell lost 9.7% and Bell Atlantic 17.6%. The largest step came in 1989, when the two rose 58.2% and 56.4% and the index 27.3%.

## The Multiple Doubled While Earnings per Share Rose 8%

A share price is the earnings per share times the price-to-earnings ratio, so a rise can be split into those two parts. I use the closing price at the end of a year divided by the diluted earnings per share of that same year. The ratio and the earnings behind it:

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

**Between the end of 1985 and the end of 1989 Southwestern Bell's share price rose 124.1%, its earnings per share rose 8.3%, and its price-to-earnings ratio went from 8.5 to 17.5.** At Bell Atlantic the price rose 108.9% while the earnings per share of 1989 were 0.7% lower than those of 1985, and the ratio went from 8.7 to 18.4. The S&P 500 rose 67.3% in those four years.

At the end of 1985 investors paid less than nine times earnings for both companies. Turned around, that is an earnings yield of 11.8% for Southwestern Bell, on a day on which a 10-year Treasury bond yielded 9.00%. Four years later the earnings yield was 5.7% and the bond yield 7.93%. Bond yields had been falling since [the peak in US interest rates of 1981](/articles/highest-interest-rates-in-us-history), and that helps every share with steady earnings. But the bond yield fell by about 1 percentage point and the earnings yield by 6, so it explains a small part.

My reading of the rest is that the regional companies were first priced as what the decree had made of them, local telephone companies under state regulation that were kept out of the growing parts of the industry, and that investors changed their mind in the years that followed. The data shows that the multiple doubled and when it happened. It cannot show the reason.

## Revenue Grew 3.4% a Year at Southwestern Bell

The business itself changed slowly, as the split had intended. The companies sold a regulated service in a fixed territory, so revenue could grow with the number of lines and the rates the regulators allowed. Revenue and net income per year:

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

**Southwestern Bell's revenue rose to $10,015 million in 1992 from $7,925 million in 1985, which is 3.4% a year, and Bell Atlantic's to $12,647 million from $9,084 million, or 4.8% a year.** In the first two of those years Southwestern Bell's revenue rose 1.0% in total.

The profit on that revenue was high and steady. Southwestern Bell kept 12.6% of its revenue as net income in 1985 and 13.0% in 1992, and its net income rose from $996 million to $1,302 million. Bell Atlantic's net margin went from 12.0% to 10.6%.

These are the figures of a utility, and a company that grows 3% to 5% a year on a steady margin does not triple in value in six years because of its results. For a shareholder of the old AT&T, the gain on these shares came from how the market valued the parts once they were separate.

## After 1989 the Lead Stopped Growing

Both shares against the index over the whole period in which the decree applied, and in the second tab up to December 2025:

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

**From 29 December 1989 to 8 February 1996 Southwestern Bell rose 85.1%, the S&P 500 85.7% and Bell Atlantic 29.2%.** Southwestern Bell kept the lead it had built, at 51.5% ahead of the index on the last day, and Bell Atlantic gave most of it back and ended 10.8% ahead.

The multiples had stopped rising. Southwestern Bell's price-to-earnings ratio was 17.5 at the end of 1989 and 17.0 at the end of 1992, and Bell Atlantic's went from 18.4 to 14.7. From then on the shares could rise only as fast as the earnings, and at these companies that was not fast.

The first tab ends on 8 February 1996 because the rules changed that day. The Telecommunications Act of 1996 replaced the restrictions of the decree with its own, and it gave the regional companies a way into long distance. In the years that followed the pieces were put back together. Bell Atlantic became Verizon Communications on 30 June 2000. Southwestern Bell, by then called SBC Communications, bought AT&T itself on 18 November 2005 and took its name. From that day the share with the AT&T name was that of the regional company that had received 9.49% of the value in 1984.

Counted from 30 December 1983, the former Bell Atlantic was last ahead of the S&P 500 at a month end in September 2001 and the former Southwestern Bell in March 2009. In December 2025 Southwestern Bell, by then called AT&T, stood at 6.7 times its starting price and Bell Atlantic, by then Verizon, at 5.6 times, against 41.5 times for the S&P 500, all without dividends.

## Then and Now: PayPal's Multiple Went Up and Came Back

On 17 July 2015 eBay gave its shareholders one share of PayPal for each share of eBay. Here too the part that was handed out was worth more than what the parent kept. With one share for one share the two closing prices can be compared directly: PayPal closed that day at $38.39 and eBay at $27.90, so PayPal was 57.9% of the two together. The share prices, and PayPal's multiple and earnings:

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

**On 30 December 2022 PayPal stood 85.5% above its close of 17 July 2015, against 80.5% for the S&P 500 and 48.6% for eBay.** On 23 July 2021 it had been eight times that starting price, at 803.7 with 17 July 2015 as 100, and from that high it lost 76.9%.

Split in the same two parts, PayPal is the reverse of the regional telephone companies. Its diluted earnings per share rose to $2.09 in 2022 from $1.00 in 2015, so the business doubled its earnings. The price-to-earnings ratio went from 36.2 at the end of 2015 to 66.2 at the end of 2020, and at the end of 2022 it was 34.1, slightly below where it had started. Over the whole period the shareholder got the growth in earnings and nothing from the multiple.

For the shares that come out of a breakup I would therefore split every gain into earnings and multiple before judging it. At Southwestern Bell the multiple doubled in four years and held, on earnings that grew 8.3%. At PayPal it nearly doubled in five years and was gone two years later. A gain from the multiple is a change in what investors are willing to pay, and it lasts as long as they keep paying it. The earnings per share are the series to watch in the years after a breakup, next to the multiple at which the new shares start trading.

### Data and method

**Source:** the daily closing prices of Southwestern Bell (ticker T), Bell Atlantic (ticker VZ) and the S&P 500 from 21 November 1983 to 31 December 2025, and of PayPal, eBay and the S&P 500 from 6 July 2015 to 30 December 2022, the annual income statements of the two telephone companies for 1985 to 1992 and of PayPal for 2015 to 2022, and the 10-year Treasury yield, all from FinancialModelingPrep. The size of the Bell System, the dates of the settlement and the division of the business come from the opinion of the District Court for the District of Columbia of 11 August 1982. The distribution of the shares, the division of the cost and the dates of the later mergers come from the investor pages of AT&T and Verizon, and the end of the decree from the Telecommunications Act of 1996. The terms of the PayPal distribution come from eBay's press release of 26 June 2015. All are listed under Further reading.

**How the series is built:** the share prices are adjusted for later share splits and spin-offs and leave out dividends, and the S&P 500 is the price index. The prices of the regional shares start on 21 November 1983, six weeks before the breakup took effect. The statements in this dataset start in 1985. The ticker T belongs to the former Southwestern Bell and VZ to the former Bell Atlantic. The AT&T that was broken up and the five other regional companies (Ameritech, BellSouth, NYNEX, Pacific Telesis and US West) were later taken over and have no prices in the dataset.

**What I did to it:** the share prices of 1983 to 2025 are set to 100 on 30 December 1983, the last close before the breakup, and those of PayPal and eBay on 17 July 2015. A share against the index is its price divided by the S&P 500, also set to 100 on that day. The chart that runs to December 2025 takes the last close of each month. The price-to-earnings ratio is the closing price at the end of the year divided by the diluted earnings per share of that year, and the earnings yield is its inverse. Growth per year is the compound rate between the first and the last year. The net margin is net income divided by revenue.

**Limits:** two of the seven regional companies are not the whole breakup, and the parent is missing, so I cannot say what a shareholder who kept all eight shares earned. Without dividends the lead of the regional shares over the index is understated, because they paid more dividend than the average share in the index. For the same reason the two shares are not as far behind the index in December 2025 as the second tab shows. The division of 28.5% and 71.5% is a tax figure of AT&T, which I read as the division of the market value at the time. The multiple of 1984 cannot be calculated because the statements start in 1985, and for Southwestern Bell the revenue of 1988 in the dataset is lower than that of the years around it, which I could not check against a filing. That the higher multiple came from a changed view of the regional companies is my reading and cannot be tested with these numbers.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([historical data and statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** United States District Court for the District of Columbia, "[United States v. American Telephone and Telegraph Co., 552 F. Supp. 131](https://static.case.law/f-supp/552/html/0131-01.html){:target="_blank"}" (11 August 1982), the opinion that approved the breakup, with the size of the Bell System and the restrictions on the regional companies. AT&T, "[Cost Basis Guide: AT&T Corp. worksheet](https://investors.att.com/stockholder-services/cost-basis-guide/worksheet/att-corp){:target="_blank"}" and "[AT&T Inc. worksheet](https://investors.att.com/stockholder-services/cost-basis-guide/worksheet/att-inc){:target="_blank"}", for the one share per ten, the allocation factors of 0.285 and 0.0949 and the acquisition of 18 November 2005. United States Congress, "[Telecommunications Act of 1996, Public Law 104-104](https://www.govinfo.gov/content/pkg/PLAW-104publ104/html/PLAW-104publ104.htm){:target="_blank"}" (8 February 1996), section 601 on the AT&T consent decree. Verizon, "[History and Timeline](https://www.verizon.com/about/our-company/history-and-timeline){:target="_blank"}", for 30 June 2000, and eBay, "[eBay Inc. Board Approves Completion of eBay and PayPal Separation](https://www.ebayinc.com/stories/news/ebay-inc-board-approves-completion-of-ebay-and-paypal-separation/){:target="_blank"}" (26 June 2015).

{% include ft-charts-script.html %}
