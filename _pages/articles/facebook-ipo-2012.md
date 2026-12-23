---
title: "Facebook's 2012 IPO: Half Gone by September, Saved by Phones"
seo_title: "Facebook IPO 2012: Why the Shares Halved, and How They Recovered"
date: 2030-03-05 15:00:00 +0100
last_modified_at: 2028-10-31
permalink: /articles/facebook-ipo-2012
excerpt: "Facebook listed at $38 in May 2012 and was worth less than half of that by September, as its users moved to phones where it barely sold ads. Fifteen months after the listing, phones brought in about two fifths of its advertising, and the shares were back above $38."
description: "The Facebook IPO of 2012: the $38 listing, the Nasdaq glitch, a 53% fall by September and the move to mobile ads that brought the shares back above $38 in August 2013."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Facebook's listing was the largest by an American technology company up to then, and it came just as the company's users were leaving the screen it knew how to sell ads on."
cover:
  image: /assets/images/articles/facebook-ipo-2012/cover.jpg
  alt: "A hand holding a black smartphone with a blank, brightly lit white screen in front of a grey wall."
  credit: "Hand holding smartphone with blank white screen, Santeri Viinamäki, CC BY-SA 4.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Hand_holding_smartphone_with_blank_white_screen.jpg"
  position: "50% 55%"
  creator: "Santeri Viinamäki"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On the evening of 17 May 2012 Facebook sold 421 million shares at $38 each, raising about $16 billion.[^pricing] It was the largest listing of a technology company in the United States up to then, and at that price the company was valued at roughly $100 billion, eight years after Mark Zuckerberg had started it in a Harvard dormitory. The next morning trading on the Nasdaq got off to a messy start, and by the close the shares stood just 23 cents above the price they had been sold at.

Why did a company that was growing this fast lose half its value in its first four months as a listed company? Because its users were moving from computers to phones faster than it could sell ads on phones, and the listing came just as that started to show in its numbers. Once Facebook proved it could sell those ads, the shares recovered just as fast. The figures here come from Facebook's accounts since 2009 and its share price since the listing, compared with the S&P 500.

## Users Moved to Phones Before the Ads Did

Facebook made almost all of its money from ads on the right side of its website, seen on a computer screen. By 2012 more and more of its users opened Facebook on a phone instead, in an app that until that spring showed no ads at all. Every hour a user spent on the phone was an hour Facebook earned very little from.

A week before the listing Facebook updated its prospectus, the document that tells buyers what they are buying, to say just that. Analysts at the banks selling the shares lowered their forecasts, and Morgan Stanley, the lead bank, passed the new figures on to some of its larger clients by phone, which later cost it a $5 million fine in Massachusetts.[^ms-fine] Revenue growth was already slowing:

{% capture code_growth %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["META"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2015-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# change in revenue from the year before
growth = income["Revenue"].pct_change().loc["2010":"2015"]
```
{% endcapture %}
{% include ft-chart.html id="fip-growth" src="/assets/data/article-charts.json" label="Revenue growth of Facebook, 2010 to 2015" code=code_growth mcp="By how much did the revenue of Meta Platforms (META), then Facebook, grow in each year from 2010 to 2015?" %}

**Facebook's revenue grew by almost 90% in 2011 and by less than 40% in 2012.** For most companies growth of 37% would be very good. At $38, however, investors paid about 100 times Facebook's profit of 2011, a price that only made sense if growth stayed close to where it had been. That is why the move to phones weighed so heavily on the shares, while the business itself kept growing.

## The Listing Went Wrong From the First Hour

The first day did not help. A fault in Nasdaq's systems left more than 30,000 orders in Facebook stuck for over two hours, so many buyers and sellers did not know whether their trades had gone through. A year later the Securities and Exchange Commission fined Nasdaq $10 million for it, the largest penalty against an exchange up to then.[^sec] On the day itself Morgan Stanley bought shares to keep the price from falling below $38.

It could not keep that up for long. The shares fell by 11% on the first Monday and kept going:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["META"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-05-17", end_date="2013-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["META", "Benchmark"]]

# Facebook against its IPO price of $38, the S&P 500 against 17 May 2012, both = 100
price = close["META"].dropna() / 38 * 100
benchmark = close["Benchmark"] / close["Benchmark"].iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="fip-price" src="/assets/data/article-charts.json" label="Share price of Facebook against its IPO price and the S&P 500, 18 May 2012 to 31 December 2013" code=code_price mcp="What were the closing prices of Meta Platforms (META), then Facebook, and of the S&P 500 (^GSPC) on 18 May 2012, 4 September 2012, 2 August 2013 and 31 December 2013, from Yahoo Finance?" %}

**On 4 September 2012 Facebook's shares closed at $17.73, 53% below the price they were sold at.** The S&P 500 rose by about 8% over the same months, so the fall was Facebook's own. The first results as a listed company, at the end of July, showed revenue growth slowing again, and the shares fell by 12% the next day. In August the first lock-up ended. A lock-up is a period after a listing in which early investors and staff agree not to sell, so from then on more shares came onto the market.

Those results also showed a loss for the quarter, but that came from the listing itself. Facebook had promised its staff shares that only counted as a cost once the company was listed, so more than a billion dollars of pay was booked in one quarter.[^q2-2012] The business still made money.

## Mobile Ads Turned the Numbers

In September 2012 Zuckerberg gave his first long interview since the listing and admitted that Facebook had relied too long on a web page for phones instead of building a proper app.[^html5] The new app for the iPhone had come out a month earlier and was much faster, and Facebook began to put ads in the stream of posts itself, on every screen. Quarter after quarter the ads on phones caught up:

{% capture code_quarters %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["META"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2015-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# billions of dollars per quarter
quarters = income[["Revenue", "Operating Income"]].loc["2011Q1":"2014Q4"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="fip-quarters" src="/assets/data/article-charts.json" label="Quarterly revenue and operating income of Facebook, 2011 to 2014" code=code_quarters mcp="What were the quarterly revenue and operating income of Meta Platforms (META), then Facebook, from the first quarter of 2011 to the fourth quarter of 2014?" %}

**In the spring of 2013 about two of every five advertising dollars at Facebook came from phones, and by the end of that year more than half.**[^q2-2013][^q4-2013] At the end of 2012 it had been less than a quarter. Revenue growth went back above 50% a year, and since the new ads ran on the same apps and servers, operating income grew with it. When Facebook reported its figures for the spring quarter in July 2013, the shares rose by 30% in a day.

At the start of August 2013 the shares closed above $38 for the first time since their first day. It had taken 15 months. In that time Facebook had learned to earn money from ads on phones, something it had barely known how to do a year earlier.

## From $38 to Seventeen Times as Much

From there the shares mostly went up. Facebook was renamed Meta Platforms in 2021 and went through [a fall of three quarters in 2022](/articles/meta-metaverse-slump-2022), but over the whole stretch the price of the listing looks low in hindsight:

{% capture code_long %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["META"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-05-17", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["META", "Benchmark"]]

# Facebook against its IPO price of $38, the S&P 500 against 17 May 2012, both = 100
price = close["META"].dropna() / 38 * 100
benchmark = close["Benchmark"] / close["Benchmark"].iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="fip-long" src="/assets/data/article-charts.json" label="Share price of Facebook (Meta) against its IPO price and the S&P 500, 18 May 2012 to 31 December 2025" code=code_long mcp="What were the closing prices of Meta Platforms (META) and the S&P 500 (^GSPC) on 18 May 2012 and 31 December 2025, from Yahoo Finance?" %}

**At the end of December 2025 a share sold for $38 in 2012 was worth about $660, some 17 times the listing price.** The S&P 500 rose about fivefold over the same years, without dividends in either case. Someone who bought on the first day and sold in September 2012 lost half their money, while someone who held on did far better than the market. The price paid on the first day was the same for both. What decided the outcome was whether the business could follow its users to their phones.

## Then and Now: Uber Waited Four Years for a Profit

Uber, the ride-hailing company, listed on the New York Stock Exchange on 10 May 2019 at $45 a share, at the low end of the range its banks had set. It closed its first day almost 8% lower. Investors had a different worry from Facebook's: Uber grew fast but had never made an operating profit, and nobody knew when it would. The shares spent most of the next four years below the listing price:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["UBER"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# operating income in billions of dollars per year
operating = income["Operating Income"].loc["2018":"2025"] / 1e9

# daily share price against its IPO price of $45, the S&P 500 against 9 May 2019, both = 100
prices = Toolkit(["UBER"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-05-09", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"][["UBER", "Benchmark"]]
price = close["UBER"].dropna() / 45 * 100
benchmark = close["Benchmark"] / close["Benchmark"].iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="fip-uber" src="/assets/data/article-charts.json" label="Share price of Uber against its IPO price and the S&P 500, 10 May 2019 to 31 December 2025, and its operating income, 2018 to 2025" code=code_then_now mcp="What was the operating income of Uber Technologies (UBER) in each year from 2018 to 2025, and its closing price and that of the S&P 500 (^GSPC) on 9 May 2019, 10 May 2019 and 31 December 2025?" %}

**Uber's shares closed below $45 on about three of every four trading days until the end of 2023, the year it made its first operating profit.**[^uber] From November 2023, as that profit came into view, they did not close below the listing price again. At the end of 2025 they were worth about 80% more than $45, although the S&P 500 had more than doubled over the same years.

Both companies were large and widely used when they listed. What investors doubted was the way they made money, which meant ads on phones for Facebook and a profit on rides and deliveries for Uber. As I read it, the shares came back once the results answered that one question. The data shows the timing, not the cause. A professional looking at a listing like this would first work out which question investors are asking. Then they would find the one number in the quarterly results that answers it, and follow that number next to the share price.

[^pricing]: [Facebook, "Facebook Announces Pricing of Initial Public Offering", 17 May 2012](https://about.fb.com/news/2012/05/facebook-announces-pricing-of-initial-public-offering/){:target="_blank"}
[^ms-fine]: [Fox Business (Reuters), "Mass. Fines Morgan Stanley $5M Over Facebook Research", 17 December 2012](https://www.foxbusiness.com/features/mass-fines-morgan-stanley-5m-over-facebook-research){:target="_blank"}
[^sec]: [US Securities and Exchange Commission, "SEC Charges NASDAQ for Failures During Facebook IPO", 29 May 2013](https://www.sec.gov/news/press/2013/2013-95.htm){:target="_blank"}
[^q2-2012]: [Facebook, "Facebook Reports Second Quarter 2012 Results", 26 July 2012](https://investor.atmeta.com/investor-news/press-release-details/2012/Facebook-Reports-Second-Quarter-2012-Results/default.aspx){:target="_blank"}
[^html5]: [TechCrunch, "Mark Zuckerberg: Our Biggest Mistake With Mobile Was Betting Too Much On HTML5", 11 September 2012](https://techcrunch.com/2012/09/11/mark-zuckerberg-our-biggest-mistake-with-mobile-was-betting-too-much-on-html5){:target="_blank"}
[^q2-2013]: [Facebook, "Facebook Reports Second Quarter 2013 Results", 24 July 2013](https://investor.atmeta.com/investor-news/press-release-details/2013/Facebook-Reports-Second-Quarter-2013-Results/default.aspx){:target="_blank"}
[^q4-2013]: [Facebook, "Facebook Reports Fourth Quarter and Full Year 2013 Results", 29 January 2014 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0001326801/000132680114000003/fb-12312013xex991.htm){:target="_blank"}
[^uber]: [Uber, "Uber Announces Results for Fourth Quarter and Full Year 2023", 7 February 2024](https://investor.uber.com/news-events/news/press-release-details/2024/Uber-Announces-Results-for-Fourth-Quarter-and-Full-Year-2023/default.aspx){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Facebook (renamed Meta Platforms in 2021, ticker META) for 2009 to 2015 and its quarterly accounts for 2011 to 2014, and the yearly accounts of Uber (UBER) for 2018 to 2025, are from FinancialModelingPrep. Daily closing prices of Facebook from 18 May 2012 and of Uber from 10 May 2019, both to 31 December 2025, and of the S&P 500 (^GSPC) over the same periods, are from Yahoo Finance. The mobile shares of advertising revenue are Facebook's own figures from its results releases; the events follow Facebook, the SEC, Reuters, TechCrunch and Uber.

**How the series is built:** both companies' years are calendar years. Operating income is revenue minus the costs of running the business, before interest and tax. Prices are closing prices adjusted for splits and without dividends; Meta paid its first dividend in March 2024 and Uber paid none.

**What I did to it:** each share price is set to 100 at its IPO price ($38 for Facebook, $45 for Uber), and the S&P 500 to 100 on the day before each listing (17 May 2012 and 9 May 2019). Facebook's revenue was $3.71 billion in 2011, $5.09 billion in 2012 (+37.1%) and $7.87 billion in 2013 (+54.7%); it grew 88.0% in 2011. Its net income was $1.0 billion in 2011, so at the IPO's valuation of about $104 billion the price was about 100 times that year's profit. In the second quarter of 2012 its operating income was -$0.74 billion, after $1.1 billion of share-based pay. Facebook closed at $38.23 on 18 May 2012, fell 11.0% on 21 May and 11.7% on 27 July, and closed at its low of $17.73 on 4 September 2012 (-53.3% from $38), when the S&P 500 stood 7.7% above 17 May. It rose 29.6% on 25 July 2013, first closed above $38 again on 2 August 2013 and ended 2025 at $660.09 (17.4 times $38; S&P 500 5.25 times). Mobile advertising was about 23% of advertising revenue in the fourth quarter of 2012, 41% in the second quarter of 2013 and 53% in the fourth quarter of 2013. Uber closed at $41.57 on 10 May 2019 (-7.6%), closed below $45 on 74.9% of trading days to 31 December 2023 (last time on 1 November 2023), and ended 2025 at $81.71 (+81.6%; S&P 500 +137.6% from 9 May 2019). Its operating income was -$1.83 billion in 2022, $1.11 billion in 2023 and $5.57 billion in 2025.

**Limits:** FinancialModelingPrep's figures can differ a little from the companies' own presentation. Facebook's quarterly figures for 2011 come from its prospectus, as it was not yet listed. The valuation at the IPO depends on the share count used, so sources give between about $100 billion and $104 billion. Uber's low of March 2020 came with the pandemic, not with doubts about its listing.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the SEC's [order against Nasdaq of 29 May 2013](https://www.sec.gov/news/press/2013/2013-95.htm){:target="_blank"}, which describes minute by minute what went wrong on the first morning; and Facebook's [results for the fourth quarter of 2013](https://www.sec.gov/Archives/edgar/data/0001326801/000132680114000003/fb-12312013xex991.htm){:target="_blank"}, the first quarter in which phones brought in more than half of its advertising.

{% include ft-charts-script.html %}
