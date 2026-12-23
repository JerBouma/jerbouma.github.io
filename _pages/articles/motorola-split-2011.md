---
title: "Motorola's Split: Phones Went to Google, Radios Paid Off"
seo_title: "Motorola's 2011 Split: Revenue, Margins and Share Price"
date: 2030-07-30 15:00:00 +0200
last_modified_at: 2031-04-15
permalink: /articles/motorola-split-2011
excerpt: "Motorola split in two on 4 January 2011. Google bought the phone half for $12.5 billion and agreed to sell most of it on less than two years after the deal closed, while the half that made police radios had an operating margin of about 26% by 2025."
description: "Motorola's 2011 split into Motorola Mobility and Motorola Solutions: revenue, operating margin and share price before and after, and DowDuPont's 2019 split as a later case."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Motorola made the first handheld mobile phone and, in the RAZR, one of the best-selling phones ever. Within five years of that success the phones were a separate company, and soon after they belonged to Google."
cover:
  image: /assets/images/articles/motorola-split-2011/cover.jpg
  alt: "Two Motorola RAZR V3 flip phones lying open next to each other on a wooden table, one black and one silver, showing their flat keypads with blue lit keys."
  credit: "Motorola razr v3xx flip phone, photo by NextG50, CC BY-SA 4.0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Motorola_razr_v3xx_flip_phone_at%26t_wireless_taken_2023.jpg"
  position: "50% 50%"
  creator: "NextG50"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On the morning of 4 January 2011, Motorola stopped being one company. Shareholders received one share of a new company, Motorola Mobility, for every eight Motorola shares they held. Mobility took the phones and the cable television boxes. What was left was renamed Motorola Solutions. It kept the radios that police officers, firefighters and warehouse staff carry, as well as the old company's stock market listing and accounting history.[^split]

Why would a company split off the business it is best known for? Motorola's phones had swung from a record year to heavy losses, and they dragged the whole company's profits and share price down with them. Seven months after the split Google offered $12.5 billion for the phone half. Less than two years after that deal closed, Google agreed to sell most of the business on for less than a quarter of that price. The half that stayed grew slowly and came to earn far more on each dollar of sales. For anyone reading company accounts, the story shows how one volatile business can hide the quality of the rest. The figures come from Motorola's yearly accounts from 1985 to 2008, those of Motorola Solutions from 2010 to 2025, and the share price from 2004 to the end of 2025.

## From Car Radios to the RAZR

Motorola started in Chicago in 1928 and took its name from the car radios it made in the 1930s. After the war it built two-way radios for the police and the army, then chips and pagers. In 1983 the American regulator approved its DynaTAC 8000X, the first handheld mobile phone sold to the public, and by the 1990s Motorola was one of the largest phone makers in the world.

The phones made it a much larger company. In the 1990s sales more than tripled, as mobile phones went from a business tool to something almost everyone owned:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue in billions of dollars: Motorola as a whole to 2008, Motorola Solutions from 2010
motorola = income["Revenue"].loc["1985":"2008"] / 1e9
motorola_solutions = income["Revenue"].loc["2010":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="mot-revenue" src="/assets/data/article-charts.json" label="Revenue of Motorola, 1985 to 2008, and of Motorola Solutions, 2010 to 2025, in billions of dollars" code=code_revenue mcp="What was the revenue of Motorola Solutions (MSI), which carries the history of Motorola Inc., in each year from 1985 to 2025?" %}

**Motorola's revenue peaked at about $43 billion in 2006, the year the RAZR was at its height.** The RAZR was a thin metal flip phone that came out in 2004 and sold some 130 million units in about four years.[^razr] It made Motorola fashionable again after a hard start to the decade, when the end of the dot-com boom left it with losses in 2001 and 2002.

The success did not last. Rivals brought out thin phones of their own, Motorola cut the price of the RAZR to keep it selling, and it had no new hit to follow it. Then, in 2007, Apple showed the iPhone, which [grew to two thirds of Apple's revenue](/articles/apple-iphone-2007). Motorola's sales fell to $30 billion in 2008. From 2010 the accounts are those of Motorola Solutions alone, after the phones had left the books, so its revenue starts again at a much lower level.

## The Phones Took the Shares Down

The phones were Motorola's largest business, and once they stopped growing they lost money. In 2007 the phones still brought in about half of the company's sales and lost more than a billion dollars, and in 2008 they lost almost twice as much.[^tenk] The share price had already turned:

{% capture code_before %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-12-31", end_date="2011-01-03", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["MSI", "Benchmark"]].dropna()

# both = 100 at the close of 31 December 2003
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="mot-before" src="/assets/data/article-charts.json" label="Share price of Motorola against the S&P 500, 31 December 2003 to 3 January 2011" code=code_before mcp="What were the closing prices of Motorola Solutions (MSI) and the S&P 500 (^GSPC) at the end of each year from 2003 to 2010, set to 100 on 31 December 2003, from Yahoo Finance?" %}

**From their record in October 2006 to their low in March 2009, Motorola's shares lost almost nine tenths of their value.** In the RAZR years they had about doubled. The financial crisis pulled the whole market down from the autumn of 2008, but Motorola had fallen much further than the S&P 500 well before that.

Investors started to push for a change. Carl Icahn, the activist investor who owned a stake, fought for a seat on the board in 2007 and lost, then came back the next year with a call to split the company. Ed Zander, chief executive since 2004, had left at the end of 2007. On 26 March 2008 the board said it would separate the phones from the rest and create two listed companies, at first in 2009.[^plan] That summer Motorola hired Sanjay Jha from the chip maker Qualcomm to run the phones. He bet on Google's free Android software, and the Droid, sold through Verizon from November 2009, gave the business its first success in years. The crisis and the time it took to fix the phones pushed the split back to the start of 2011.

## Google Paid $12.5 Billion for the Phones

Motorola Mobility's time as a listed company was short. On 15 August 2011 Google offered $40 a share in cash, about $12.5 billion in total. That was more than one and a half times the price at which the shares had closed the Friday before.[^google] Google wanted the patents as much as the phones: Android phone makers were being sued over patents by Apple and Microsoft, and Motorola Mobility owned thousands of them, built up over decades of radio and phone research. For the shareholders who had held on, the cash offer was a good outcome for the half of Motorola that had been losing money.

For Google it went less well. The deal closed in May 2012, Motorola's phones kept losing money, and in January 2014 Google agreed to sell the business to Lenovo, the Chinese computer maker, for less than $3 billion. Google kept most of the patents.[^lenovo] Motorola Solutions had slimmed down in the meantime too: it sold its mobile network equipment to Nokia Siemens Networks in April 2011, and in October 2014 it sold its enterprise business, the scanners and handheld computers used in warehouses and shops, to Zebra Technologies.[^zebra]

What was left was a company that made two-way radios, the networks behind them, and later the software and video cameras used by police forces and emergency services. Its customers were mostly governments, which bought on long contracts and paid for years of service after the sale. The operating margin, the share of revenue left as profit before interest and taxes, shows what that business earns:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# operating income as a share of revenue; 2009 mixes both companies and is left out
operating_margin = (income["Operating Income"] / income["Revenue"]).loc["1985":"2025"]
operating_margin.loc["2009"] = None
```
{% endcapture %}
{% include ft-chart.html id="mot-margin" src="/assets/data/article-charts.json" label="Operating margin of Motorola, 1985 to 2008, and of Motorola Solutions, 2010 to 2025" code=code_margin mcp="What was the operating margin of Motorola Solutions (MSI), operating income divided by revenue, in each year from 1985 to 2025?" %}

**In 2025 Motorola Solutions kept about 26% of its revenue as operating income, about twice as much as the old Motorola did in its best year from 1985 to 2008.** With the phones, the margin moved between losses and about 13%, the level of 2005. Without them it was about 10% in the first year after the split, and it rose over the following years as the company sold more software and services and bought makers of police cameras and control-room software. The one deep dip, in 2014, came from a one-off charge for moving a large part of its pension plan to an insurer and paying lump sums to former employees.

The company was much smaller than the old Motorola. In 2025 Motorola Solutions had revenue of about $11.7 billion, a little more than a quarter of Motorola's sales in 2006, and net income of $2.2 billion.

## The Half That Stayed Outgrew the Market

The radio business had always been the dull part of Motorola. Its customers were city councils and police forces, whose budgets grow slowly. Over the fifteen years after the split, its shares did far better than the market:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MSI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2011-01-04", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["MSI", "Benchmark"]].dropna()

# both = 100 at the close of 4 January 2011, the first day Motorola Solutions traded on its own
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="mot-after" src="/assets/data/article-charts.json" label="Share price of Motorola Solutions against the S&P 500, 4 January 2011 to 31 December 2025" code=code_after mcp="What were the closing prices of Motorola Solutions (MSI) and the S&P 500 (^GSPC) at the end of each year from 2011 to 2025, set to 100 on 4 January 2011, from Yahoo Finance?" %}

**From its first day on its own to the end of 2025, the share price of Motorola Solutions rose almost tenfold, against a little over five times for the S&P 500.** That is even after a fall of about a sixth during 2025 itself. Part of the rise came from buybacks: over those years the company bought back about half of its own shares, so each remaining share had a claim on a larger part of the profit.

For someone who held Motorola shares in 2010, Motorola Solutions is only half of the outcome. The other half was the Mobility shares, which Google bought for $40 each in 2012. The radio business had earned good margins inside Motorola as well, but the losses of the phones hid them. After the split its results could be read on their own, and each half could be owned by investors who wanted that kind of business.

## Then and Now: DowDuPont in Three

Dow Chemical and DuPont, two of the oldest American chemical companies, merged in August 2017 with a plan to split the combined company into three. It did so in 2019: Dow, the bulk chemicals and plastics business, was spun off (handed to shareholders as a separate company) on 1 April, and Corteva, the seeds and crop protection business, on 1 June. The company that stayed, with the specialty materials, took the DuPont name.[^corteva] The three parts went very different ways:

{% capture code_dowdupont %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CTVA", "DOW", "DD"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-06-03", end_date="2024-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["CTVA", "DOW", "DD", "Benchmark"]].dropna()

# all = 100 at the close of 3 June 2019, the first day Corteva traded on its own
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="mot-dowdupont" src="/assets/data/article-charts.json" label="Share prices of Corteva, Dow and DuPont against the S&P 500, 3 June 2019 to 31 December 2024" code=code_dowdupont mcp="What were the closing prices of Corteva (CTVA), Dow (DOW), DuPont (DD) and the S&P 500 (^GSPC) at the end of each year from 2019 to 2024, set to 100 on 3 June 2019, from Yahoo Finance?" %}

**By the end of 2024 Corteva's shares had risen by about 130% since June 2019, while Dow's had lost about a sixth.** DuPont ended about where it started, and the S&P 500 had more than doubled. Inside one company the seed business and the plastics business, which rises and falls with the economy, were priced together. Once they were apart, investors could price each on its own results.

Motorola and DowDuPont show the same thing: a group can hold a business with steady, high margins next to one that swings, and the accounts of the whole show mostly the swings. For a company that plans a split, a professional would look at what each segment earns and how much it varies from year to year, at how much value the market puts on each part before the split, and at the debt and pension obligations that each half takes with it.

[^split]: [Motorola Solutions, "Motorola Solutions Completes Separation, Begins Trading as MSI on NYSE", 4 January 2011](https://www.motorolasolutions.com/newsroom/press-releases/motorola-solutions-completes-separation-begins-trading-as-msi-on-nyse.html){:target="_blank"}
[^razr]: [GSMArena, "Flashback: Motorola RAZR V3 - the little clamshell that could", 24 November 2019](https://m.gsmarena.com/flashback_motorola_razr_v3-news-40230.php){:target="_blank"}
[^tenk]: [Motorola, annual report on Form 10-K for 2008, filed with the SEC](https://www.sec.gov/Archives/edgar/data/68505/000095013709001324/c49054e10vk.htm){:target="_blank"}
[^plan]: [Motorola, "Motorola Commences Process to Create Two Independent, Industry-Leading Companies", 26 March 2008](https://www.sec.gov/Archives/edgar/data/0000068505/000089882208000323/motopressrelease.htm){:target="_blank"}
[^google]: [TechCrunch, "Google Buys Motorola Mobility For $12.5B, Says Android Will Stay Open", 15 August 2011](https://techcrunch.com/2011/08/15/breaking-google-buys-motorola-for-12-5-billion/){:target="_blank"}
[^lenovo]: [Google, "Lenovo to acquire Motorola Mobility", 29 January 2014](https://blog.google/company-news/inside-google/company-announcements/lenovo-to-acquire-motorola-mobility/){:target="_blank"}
[^zebra]: [Motorola Solutions, "Zebra Technologies Completes Acquisition of Motorola Solutions' Enterprise Business", 27 October 2014](https://www.motorolasolutions.com/newsroom/press-releases/zebra-technologies-completes-acquisition-motorola-solutions-enterprise-busi.html){:target="_blank"}
[^corteva]: [DuPont, "DuPont Becomes Independent Company, Uniquely Positioned to Drive Innovation-Led Growth and Shareholder Value", 3 June 2019](https://www.investors.dupont.com/news-and-media/press-release-details/2019/DuPont-Becomes-Independent-Company-Uniquely-Positioned-to-Drive-Innovation-Led-Growth-and-Shareholder-Value/default.aspx){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Motorola Solutions (ticker MSI), which carry those of Motorola Inc. before the split, for 1985 to 2025 are from FinancialModelingPrep. Daily closing prices of Motorola Solutions and the S&P 500 (^GSPC) from 31 December 2003 to 31 December 2025, and of Corteva (CTVA), Dow (DOW) and DuPont (DD) from 3 June 2019 to 31 December 2024, are from Yahoo Finance. The segment figures for the phones, the dates of the events and the terms of the deals follow the filings and reports in the sources.

**How the series is built:** the accounts to 2008 are those of Motorola as a whole, as it reported them. From 2010 they are those of Motorola Solutions alone, restated without the businesses that left. The figures for 2009 in the data mix the two and are left out. From 2012 the figures also leave out the enterprise business sold to Zebra in 2014, while 2010 and 2011 still include it. Operating margin is operating income divided by revenue.

**What I did to it:** the share prices are set to 100 at the close of 31 December 2003 (Motorola before the split), 4 January 2011 (Motorola Solutions) and 3 June 2019 (Corteva, Dow and DuPont), each with the S&P 500. Motorola's revenue was $42.88 billion in 2006 and $30.15 billion in 2008; Motorola Solutions' revenue was $7.62 billion in 2010 and $11.68 billion in 2025, with net income of $2.15 billion in 2025. The operating margin was 13.1% in 2005, 9.9% in 2010 and 25.6% in 2025. Motorola's shares stood at 209.1 at their record of 13 October 2006 and 24.7 at their low of 6 March 2009, a fall of 88.2%. Motorola Solutions closed at $39.77 on 4 January 2011 and $383.32 on 31 December 2025, 963.8 against 538.9 for the S&P 500. The diluted share count of Motorola Solutions fell from about 338 million in 2010 to about 169 million in 2025. At the end of 2024 Corteva stood at 229.6, Dow at 83.7, DuPont at 100.2 and the S&P 500 at 214.3.

**Limits:** the prices before the split are adjusted by Yahoo Finance for the Mobility spin-off and the one-for-seven reverse split, so they show the changes of the time, not the prices traded. None of the price lines includes dividends, and Motorola Mobility is not in the data because it was taken over. FinancialModelingPrep's figures can differ a little from the company's own presentation. The data shows the timing, not the cause: how much of the later rise came from the split itself, from the acquisitions or from the buybacks is my reading of the events.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Patrick J. Cusatis, James A. Miles and J. Randall Woolridge (1993), ["Restructuring through spinoffs: The stock market evidence"](https://doi.org/10.1016/0304-405X(93)90009-Z){:target="_blank"}, *Journal of Financial Economics* 33(3), 293-311; Philip G. Berger and Eli Ofek (1995), ["Diversification's effect on firm value"](https://doi.org/10.1016/0304-405X(94)00798-6){:target="_blank"}, *Journal of Financial Economics* 37(1), 39-65; and Lane Daley, Vikas Mehrotra and Ranjini Sivakumar (1997), ["Corporate focus and value creation: Evidence from spinoffs"](https://doi.org/10.1016/S0304-405X(97)00018-4){:target="_blank"}, *Journal of Financial Economics* 45(2), 257-281.

{% include ft-charts-script.html %}
