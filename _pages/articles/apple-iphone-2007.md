---
title: "The iPhone: How One Phone Became Two Thirds of Apple"
seo_title: "iPhone Revenue Share: How One Phone Took Over Apple, 2007 to 2015"
date: 2030-04-16 15:00:00 +0200
last_modified_at: 2030-11-26
permalink: /articles/apple-iphone-2007
excerpt: "Apple showed the iPhone in January 2007, when it was still a maker of computers and music players. Less than nine years later the phone brought in two thirds of Apple's revenue, which had grown twelvefold, and the operating margin had more than doubled."
description: "iPhone revenue share of Apple from 2007 to 2015: how one phone became two thirds of revenue, lifted the margins and drove the share price, with fiscal 2025 for comparison."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Apple went into 2007 as a computer company that had found a second life with a music player. A phone that Jobs first teased as three separate products ended up paying for nearly everything."
cover:
  image: /assets/images/articles/apple-iphone-2007/cover.jpg
  alt: "Three white-fronted iPhones of the 2015 generation side by side on a brushed metal surface, the larger Plus model in the middle, their screens showing blurred wallpapers."
  credit: "iPhone 6s and 6s Plus, photo by Pangkakit, CC BY 2.5 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Apple_iPhone.jpg"
  position: "50% 50%"
  creator: "Pangkakit"
  license: "https://creativecommons.org/licenses/by/2.5/"
---

On 9 January 2007 Steve Jobs walked on stage at the Macworld conference in San Francisco and said Apple would show three products that day: a widescreen iPod with touch controls, a mobile phone and a device for the internet. Then he told the audience that all three were one device, the iPhone.[^keynote] It would go on sale in the United States in June, at $499 or $599 and only through the carrier Cingular. The same morning Apple Computer dropped the word "Computer" from its name, and by the close its shares had risen by 8% on a day when the S&P 500 did not move.

What did one phone do to a company that until then sold computers and music players? In less than nine years Apple's revenue grew about twelvefold, and in the year to September 2015 the iPhone brought in two thirds of it. The company also kept far more of each dollar it sold. That brought a risk Apple had not had before: its results came to depend on how many people bought one new phone each autumn. The figures here are Apple's yearly accounts from 2000 to 2025 and its share price from the day before the launch, set against the S&P 500.

## The Phone Took Off Once It Cost $199

The first iPhone went on sale on 29 June 2007, and people queued outside the shops for it. It was still an expensive phone that only worked on one network and could not run apps made by anyone other than Apple. Ten weeks after the launch Apple cut the price of the larger model to $399. After complaints from the people who had paid full price, Jobs offered each of them $100 to spend in Apple's stores.

The second model changed the deal. The iPhone 3G of July 2008 cost $199 with a two-year contract at AT&T, the name Cingular now went by. The carrier paid most of the price of the phone and earned it back through the monthly bills.[^3g] The day before it went on sale Apple opened the App Store, where other companies could sell programs for the phone.[^appstore] Apple's sales grew fast from then on, even through the recession of 2008 and 2009:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# Apple restated fiscal 2007 to 2009 in its 10-K/A of 25 January 2010: revenue, gross profit and operating income
restated = {"2007": (24.578, 8.152, 4.407), "2008": (37.491, 13.197, 8.327), "2009": (42.905, 17.222, 11.740)}
for year, (sales, gross, operating) in restated.items():
    income.loc[year, ["Revenue", "Gross Profit", "Operating Income"]] = [sales * 1e9, gross * 1e9, operating * 1e9]

# revenue in billions of dollars per fiscal year (to the end of September)
revenue = income["Revenue"].loc["2000":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="iph-revenue" src="/assets/data/article-charts.json" label="Revenue of Apple in billions of dollars per fiscal year, 2000 to 2015 and 2000 to 2025" code=code_revenue mcp="What was the yearly revenue of Apple (AAPL) in each fiscal year from 2000 to 2025?" %}

**Apple's revenue grew to more than four times its size in four years, from $24.6 billion in the year to September 2007 to $108 billion in the year to September 2011.** Sales of the Mac more than doubled in those years, while those of the iPod ended a little lower than they began.[^products] The iPad was added in 2010, but the phone grew fastest. By 2011 it was already the largest thing Apple sold. Next to that, the phone made the other products easier to sell, because they all ran through the same iTunes account and later the same apps.

## Two Thirds of the Company by 2015

For a few years Apple sold one new iPhone a year, and rivals that ran Google's Android caught up. Samsung in particular sold phones with larger screens, which Apple did not have. Two things changed that in 2014. In January China Mobile, the largest carrier in the world, started selling the iPhone, and in September Apple launched the iPhone 6 and 6 Plus, its first phones with large screens. The year that followed was the high point of the phone's share of Apple:

{% capture code_mix %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# revenue per product in billions of dollars per fiscal year
segments = toolkit.get_revenue_product_segmentation() / 1e9
income = toolkit.get_income_statement().T.astype(float)

# the iPhone's share of revenue (in 2011 Apple named it "iPhone and related products and services")
iphone = segments.loc[["iPhone", "iPhone and related products and services"]].sum(min_count=1) * 1e9
share = (iphone / income["Revenue"]).loc["2011":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="iph-mix" src="/assets/data/article-charts.json" label="Revenue of Apple by product, fiscal 2011 to 2015 and 2011 to 2025, and the iPhone's share of revenue" code=code_mix mcp="What was the revenue of Apple (AAPL) per product segment (iPhone, iPad, Mac, services, wearables) in each fiscal year from 2011 to 2025?" %}

**In the year to September 2015 the iPhone brought in two thirds of Apple's revenue, up from about two fifths in 2011.** That was $155 billion from one product line, more than the whole of Apple had sold in any year before 2012.[^10k] It also showed what the company now depended on. In the next year Apple sold fewer iPhones for the first time, and its revenue fell by about 8%, the first fall since 2001, when the dot-com bust hit sales of the Mac.

The phone's share came down after that, mostly because services grew: the App Store, iCloud, Apple Music and the payments from Google for being the default search engine on the phone. In the year to September 2025 Apple's revenue was $416 billion. The iPhone was about half of it, and services about a quarter. Most of those services were sold to people who owned an iPhone, so the phone carried more of the company than its own share shows.

## Each Dollar of Sales Earned More

The phone also changed what Apple kept of its sales. The gross margin is the part of revenue left after the cost of making and shipping the products, and the operating margin is what is left after research, marketing and the other costs of running the company as well:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1999-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# Apple restated fiscal 2007 to 2009 in its 10-K/A of 25 January 2010: revenue, gross profit and operating income
restated = {"2007": (24.578, 8.152, 4.407), "2008": (37.491, 13.197, 8.327), "2009": (42.905, 17.222, 11.740)}
for year, (sales, gross, operating) in restated.items():
    income.loc[year, ["Revenue", "Gross Profit", "Operating Income"]] = [sales * 1e9, gross * 1e9, operating * 1e9]

# gross and operating profit as a share of revenue
gross_margin = (income["Gross Profit"] / income["Revenue"]).loc["2000":"2025"]
operating_margin = (income["Operating Income"] / income["Revenue"]).loc["2000":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="iph-margin" src="/assets/data/article-charts.json" label="Gross and operating margin of Apple, fiscal 2000 to 2015 and 2000 to 2025" code=code_margin mcp="What were the gross margin and operating margin of Apple (AAPL) in each fiscal year from 2000 to 2025?" %}

**Apple's operating margin went from about 13% in the year before the iPhone to 35% in fiscal 2012.** My reading is that the carriers paid Apple a high price for each phone, while the cost of research and of the shops was spread over far more sales than before. Next to that, Apple bought parts and assembly in China in such large numbers that it could set the terms. The data shows the margin, not the reasons for it.

The profit piled up as cash. By September 2012 Apple held about $120 billion in cash and investments and had no debt, and in August of that year it paid its first dividend since 1995. Both margins fell back in 2013 and stayed lower for some years, but in fiscal 2025 the gross margin was higher than at the 2012 peak, at 47%, helped by services that cost little to deliver.

## The Shares Moved With Each New Phone

Investors saw the change early. By the end of 2007, half a year after the phone went on sale, Apple's shares were worth more than twice their price on the day before Jobs showed the phone. The financial crisis wiped out that gain, and by January 2009 they had fallen by about 60% from their peak, more than the S&P 500 over the same months, even though Apple's sales kept growing. After that the shares followed the phone:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["AAPL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-08", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["AAPL", "Benchmark"]].dropna()

# both = 100 at the close of 8 January 2007, the day before the iPhone was shown
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="iph-price" src="/assets/data/article-charts.json" label="Share price of Apple against the S&P 500, 8 January 2007 to 31 December 2015 and to 31 December 2025" code=code_price mcp="What were the closing prices of Apple (AAPL) and the S&P 500 (^GSPC) on 8 January 2007, 19 September 2012, 19 April 2013 and 31 December 2025, from Yahoo Finance?" %}

**By September 2012, a week after the iPhone 5 was shown, a share of Apple was worth about eight times its price on the day before the first iPhone, while the S&P 500 was close to where it started.** Seven months later the shares were down by almost half. Revenue still grew in 2013, but much more slowly, and the margin fell for the first time since the launch. The same happened on a smaller scale in 2015 and 2016, when the shares lost about a third as iPhone sales stopped growing.

Those drops did not last. At the end of 2025 a share of Apple was worth about 89 times its price of 8 January 2007, against nearly five times for the S&P 500, both without dividends. What had changed was the kind of risk. Apple's trouble in [its near-collapse of 1997](/articles/apple-turnaround-1997) came from computers that too few people wanted. After 2007 it came from one product that almost everybody wanted but nobody had to replace every year. [Nokia](/articles/nokia-decline-smartphones), on the losing side, found out what that phone did to the market.

## Then and Now: AbbVie Knew When Its Humira Would End

AbbVie, the drug company that split off from Abbott Laboratories in 2013, had its own one-product business. Humira, an injection for rheumatoid arthritis and other inflammatory illnesses, was the best-selling medicine in the world for years. Unlike the iPhone, it had an end date: once its patents ran out, other companies could sell copies. AbbVie held them off in the United States, its largest market, until January 2023, and used the years before to buy the Botox maker Allergan in May 2020 and to bring two newer drugs, Skyrizi and Rinvoq, to the market:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["ABBV"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# revenue per product in billions of dollars per year
segments = toolkit.get_revenue_product_segmentation() / 1e9
income = toolkit.get_income_statement().T.astype(float)
humira_share = (segments.loc["H U M I R A"] * 1e9 / income["Revenue"]).loc["2014":"2025"]

# daily share price against the S&P 500, both = 100 at the close of 30 December 2022
prices = Toolkit(["ABBV"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-01-02", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"][["ABBV", "Benchmark"]].dropna()
rebased = close / close.loc["2022-12-30"] * 100
```
{% endcapture %}
{% include ft-chart.html id="iph-humira" src="/assets/data/article-charts.json" label="Revenue of AbbVie by product, 2014 to 2025, Humira's share of revenue, and AbbVie's share price against the S&P 500 to 31 December 2025" code=code_then_now mcp="What was the revenue of AbbVie (ABBV) per product (Humira, Skyrizi, Rinvoq) in each year from 2014 to 2025, and its total revenue?" %}

**Humira's sales fell by almost four fifths between 2022 and 2025, but AbbVie's revenue in 2025 was higher than in 2022.** In 2017 the drug had brought in about two thirds of AbbVie's revenue, much like the iPhone at Apple two years earlier. By 2025 it was less than a tenth, and Skyrizi and Rinvoq together sold more than Humira ever had in a year. The shares rose by about two fifths over those three years, less than the S&P 500.

Both companies came to depend on one product for about two thirds of their sales. AbbVie knew the date on which its product would start to lose its market and had years to replace it. Apple had no such date, but its sales depended on people choosing to replace their phones, and 2016 showed how quickly that could stop growing. For a company like this, a professional would follow that one product's share of revenue, how fast the next products grow, and whatever ends the first one's run: a patent date, or the time people keep their phones.

[^keynote]: [Apple, "Apple Reinvents the Phone with iPhone", press release, 9 January 2007](https://www.apple.com/newsroom/2007/01/09Apple-Reinvents-the-Phone-with-iPhone/){:target="_blank"}
[^3g]: [Apple, "Apple Introduces the New iPhone 3G", press release, 9 June 2008](https://www.apple.com/newsroom/2008/06/09Apple-Introduces-the-New-iPhone-3G/){:target="_blank"}
[^10k]: [Apple, Form 10-K for the fiscal year ended 26 September 2015 (SEC filing)](https://www.sec.gov/Archives/edgar/data/320193/000119312515356351/d17062d10k.htm){:target="_blank"}
[^products]: Apple's sales by product in its [restated annual report for fiscal 2009](https://www.sec.gov/Archives/edgar/data/320193/000119312510012091/d10ka.htm){:target="_blank"} (for 2007) and its [annual report for fiscal 2011](https://www.sec.gov/Archives/edgar/data/320193/000119312511282113/d220209d10k.htm){:target="_blank"}.
[^appstore]: [Apple, "iPhone 3G on Sale Tomorrow", press release, 10 July 2008](https://www.apple.com/newsroom/2008/07/10iPhone-3G-on-Sale-Tomorrow/){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Apple (ticker AAPL) for fiscal 2000 to 2025, with fiscal 2007 to 2009 taken from Apple's restated 10-K/A of January 2010 on EDGAR, its revenue by product for fiscal 2011 to 2025, and the yearly accounts and revenue by product of AbbVie (ABBV) for 2014 to 2025 are from FinancialModelingPrep. Daily closing prices of Apple from 8 January 2007 and of AbbVie from 2 January 2013, both to 31 December 2025, and of the S&P 500 (^GSPC) over the same periods, are from Yahoo Finance. The events follow Apple's press releases.

**How the series is built:** Apple's fiscal year ends on the last Saturday of September, so fiscal 2007 holds only the first three months of iPhone sales; AbbVie's year is the calendar year. Until 2009 Apple spread the revenue of each iPhone over two years, and it restated fiscal 2007 to 2009 in its 10-K/A filed on 25 January 2010. The figures for those three years are the restated ones, for revenue, gross profit and operating income alike, so the 2007 and 2008 figures are $24.6 billion and $37.5 billion rather than the $24.0 billion and $32.5 billion first reported, and 2009 is $42.9 billion rather than $36.5 billion first reported. The other years are as the annual reports give them. The split by product starts in fiscal 2011 in this data, so the share of the iPhone before then is not shown. Operating income is revenue minus the costs of running the business, before interest and tax. Prices are closing prices adjusted for splits and without dividends.

**What I did to it:** the share prices are set to 100 at the close of 8 January 2007 (Apple) and 30 December 2022 (AbbVie), each with the S&P 500 on the same day. "Everything else" at Apple and "all other" at AbbVie are total revenue minus the products named. Apple's revenue was $19.32 billion in fiscal 2006, $24.58 billion in 2007 (restated), $108.25 billion in 2011, $233.72 billion in 2015 (12.1 times 2006) and $416.16 billion in 2025; it fell 7.7% in 2016. iPhone revenue was $47.06 billion in 2011 (43.5% of revenue), $155.04 billion in 2015 (66.3%) and $209.59 billion in 2025 (50.4%); services were 26.2% in 2025. The operating margin was 12.7% in 2006 and 35.3% in 2012, the gross margin 29.0% in 2006, 43.9% in 2012 and 46.9% in 2025. Cash, short-term and long-term investments came to $121.2 billion at the end of fiscal 2012. The shares rose 8.3% on 9 January 2007, closed at 2.3 times the start at the end of 2007, fell 60.9% from 28 December 2007 to 20 January 2009 (S&P 500 45.5%), peaked at 8.2 times the start on 19 September 2012 (S&P 500 1.03 times), fell 44.4% to 19 April 2013 and 32.1% from 23 February 2015 to 12 May 2016, and ended 2025 at 89.1 times the start (S&P 500 4.8 times). Humira was 65.3% of AbbVie's revenue in 2017, $21.24 billion in 2022 and $4.54 billion in 2025 (-78.6%, 7.4% of revenue); Skyrizi and Rinvoq were $25.87 billion in 2025; revenue was $58.05 billion in 2022 and $61.16 billion in 2025; the shares rose 41.4% from 30 December 2022 to 31 December 2025, against 78.3% for the S&P 500.

**Limits:** FinancialModelingPrep's figures can differ a little from the companies' own presentation, and Apple has moved some items between its product lines over the years. The figures cover revenue by product, not profit by product: Apple does not report the margin of the iPhone on its own, so its part in the higher margin is my reading of the timing. Prices without dividends understate the return of both companies.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Yuqing Xing and Neal Detert (2010), "[How the iPhone Widens the United States Trade Deficit with the People's Republic of China](https://www.adb.org/publications/how-iphone-widens-united-states-trade-deficit-peoples-republic-china){:target="_blank"}", ADBI Working Paper 257, which takes apart the cost of an early iPhone and where its value was made; and Apple's own [10-K for fiscal 2015](https://www.sec.gov/Archives/edgar/data/320193/000119312515356351/d17062d10k.htm){:target="_blank"}, the year the phone reached two thirds of sales.

{% include ft-charts-script.html %}
