---
title: "Alphabet's Ad Engine: A Text Ad That Paid for Everything"
seo_title: "Google Revenue History: Alphabet's Ad Engine From 2004 to 2025"
date: 2030-03-26 15:00:00 +0100
last_modified_at: 2030-10-29
permalink: /articles/alphabet-ad-engine
excerpt: "Google listed in 2004 on the strength of small text ads next to its search results. By 2025 revenue had grown more than a hundredfold to $403 billion, ads were still about three quarters of it, and the company kept 32 cents of every dollar as operating profit."
description: "Google revenue history from the 2004 auction listing to 2025: advertising revenue, the operating margin that fell to 20% and came back to 32%, and the share price."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "A few lines of text next to a list of search results, paid for only when someone clicked, grew into a business of several hundred billion dollars a year. For twenty years it also paid for nearly everything else the company tried."
cover:
  image: /assets/images/articles/alphabet-ad-engine/cover.jpg
  alt: "Close-up of an early server rack with bare circuit boards and hard disks stacked on cork-lined shelves, held together with green and white wires."
  credit: "Google production server, a.k.a. corkboard server, c. 1999, Computer History Museum, photo by Marcin Wichary, CC BY 2.0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:CHM_Artifacts_Google_production_server,_a.k.a._corkboard_server_(2635794390).jpg"
  position: "50% 50%"
  creator: "Marcin Wichary"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 19 August 2004 Google's shares started trading on the Nasdaq after an unusual listing. Instead of letting its banks hand out the shares to their best clients, Google sold them in an online auction open to anyone. Demand fell short of what the company had hoped for, and the day before trading began, it cut the price it was asking from a range of $108 to $135 to one of $85 to $95. The shares were sold at $85, the bottom of the new range, and closed their first day at about $100.[^ipo] What buyers got was a company that made almost all of its money from small text ads next to its search results.

How did that one kind of ad hold up over the next twenty years, and what did it pay for? Revenue grew more than a hundredfold, from about $3 billion in 2004 to more than $400 billion in 2025. The profit margin, the part of revenue that is left as profit, tells more. It fell for most of the 2010s while the ad money paid for phones, video, cloud computing and self-driving cars, and it has since come back. The figures here are the accounts of Google, later Alphabet, from 2004 to 2025 and its share price from the listing, set against the S&P 500.

## Ads Sold by Auction, Paid by the Click

Google started selling ads in 2000, two years after it was founded, and from 2002 it sold them by auction, much as a smaller rival called Overture already did. An advertiser chose the search words it wanted to show up for, such as "running shoes", and bid how much it would pay each time someone clicked on its ad. Google ranked the ads on both the bid and how often people clicked on them, so an ad that nobody found useful could not just buy the top spot. The advertiser paid only when a visitor actually came to its website, which made it easy to see what the money had brought in.

From 2003 Google also placed these ads on other people's websites and shared the income with them. In the first two years after the listing revenue more than tripled:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GOOGL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# revenue in billions of dollars per year
revenue = income["Revenue"].loc["2004":"2025"] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="gad-revenue" src="/assets/data/article-charts.json" label="Revenue of Google (Alphabet) in billions of dollars per year, 2004 to 2015 and 2004 to 2025" code=code_revenue mcp="What was the yearly revenue of Alphabet (GOOGL), then Google, from 2004 to 2025?" %}

**In 2015 Google's revenue was more than 20 times what it had been in 2004, and about nine tenths of it still came from ads.** The company had bought YouTube in 2006 and given away Android to phone makers from 2008, but both mostly paid their way through more ads. The search box was where people typed what they wanted to buy, and advertisers were willing to pay well to be there.

## The 2008 Crash Hit the Shares, Not the Ads

When the financial crisis spread in 2008, companies cut their advertising budgets, and investors expected Google to suffer with them:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GOOGL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-08-18", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["GOOGL", "Benchmark"]]

# Google against its first close on 19 August 2004, the S&P 500 against 18 August 2004, both = 100
price = close["GOOGL"].dropna() / close["GOOGL"].dropna().iloc[0] * 100
benchmark = close["Benchmark"] / close["Benchmark"].iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="gad-price" src="/assets/data/article-charts.json" label="Share price of Google (Alphabet) against the S&P 500, 19 August 2004 to 31 December 2009 and to 31 December 2025" code=code_price mcp="What were the closing prices of Alphabet (GOOGL) and the S&P 500 (^GSPC) on 19 August 2004, 6 November 2007, 24 November 2008 and 31 December 2025, from Yahoo Finance?" %}

**From its peak in November 2007 to its low a year later, Google's share price fell by about two thirds, far more than the S&P 500.** The business itself hardly showed it. Revenue still grew by almost a third in 2008, and in 2009, the worst year of the recession, it grew by a little under a tenth. My reading is that search ads were among the last things an advertiser cut, because they reached people who were already looking for the product and were paid for only when they worked. The data shows only the timing.

It still took the shares until September 2012 to get back to their 2007 peak. By the end of 2025 a share was worth about 125 times its first closing price, while the S&P 500 had risen about sixfold, both without dividends.

## The Margin Paid for Everything Else

The ad business kept growing through the 2010s, but Google kept less of each dollar. The operating margin, the part of revenue left after the costs of running the business, is the clearest record of what the ad money was spent on:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GOOGL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2004-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# operating income as a share of revenue
margin = (income["Operating Income"] / income["Revenue"]).loc["2004":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="gad-margin" src="/assets/data/article-charts.json" label="Operating margin of Google (Alphabet), 2004 to 2025" code=code_margin mcp="What was the operating margin of Alphabet (GOOGL), then Google, in each year from 2004 to 2025?" %}

**Google's operating margin fell from about 35% in 2010 to about 20% in 2018.** The money went to many places at once, such as data centres for YouTube and for cloud computing, its own phones and laptops, Motorola Mobility for two years, and projects far from advertising such as self-driving cars. Next to that, Google paid Apple and other partners a growing share of its search income to be the default search engine on their phones and browsers. A court later found that those payments came to more than $26 billion in 2021 alone.[^ruling] Large fines from the European Commission in 2017, 2018 and 2019 added to the costs.

In August 2015 Larry Page put all of this under a new parent company, Alphabet. Google, with the ads, became one part of it, and the other projects were reported separately as Other Bets, so investors could see how much they lost.[^alphabet] The margin still fell further until 2018. It jumped in 2021, when advertising boomed during the pandemic, and slipped again in 2022. In January 2023 Alphabet cut about 12,000 jobs, some 6% of its staff, after years of hiring for more growth than it was now getting.[^cuts] In 2025 Alphabet kept about 32 cents of every dollar of revenue as operating profit, close to where it had been before the long slide.

## The Chatbot Scare Did Not Show in Search

In November 2022 OpenAI released ChatGPT, and many asked whether people would now put their questions to a chatbot instead of a search box, where Google sold its ads. When Google showed its own chatbot, Bard, in February 2023, the first advertisement for it gave a wrong answer about a space telescope, and Alphabet's shares fell by almost 8% that day.[^bard] The courts added to the worry. In August 2024 a federal judge ruled that Google had kept its search monopoly illegally. In September 2025, however, the judge neither ordered Google to sell its Chrome browser nor banned the payments to Apple, and the shares rose by 9% the next day.[^remedies] The search business itself kept growing:

{% capture code_search %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["GOOGL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2018-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")

# revenue per type of business, in billions of dollars per year
segments = toolkit.get_revenue_product_segmentation() / 1e9

# daily share price against the S&P 500 from the day before ChatGPT's release, both = 100
prices = Toolkit(["GOOGL"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2022-11-29", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"][["GOOGL", "Benchmark"]]
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="gad-search" src="/assets/data/article-charts.json" label="Revenue of Alphabet by type, 2018 to 2025, and its share price against the S&P 500 from 29 November 2022 to 31 December 2025" code=code_search mcp="What was the revenue of Alphabet (GOOGL) per product segment (Search and other, YouTube ads, Google Network, subscriptions, platforms and devices, Google Cloud) in each year from 2018 to 2025?" %}

**Alphabet's revenue from ads on search was about 40% higher in 2025 than in 2022, the year ChatGPT came out.** The share of ads in total revenue did fall, to about three quarters in 2025, because cloud computing and subscriptions grew faster than the ads did. The one part that did stop growing was the ads Google places on other companies' websites. By the end of 2025 the shares were worth more than three times their price on the day before ChatGPT's release.

## Then and Now: Snap Lost the Data Behind Its Ads

Google's ads worked because it owned the place where people said what they wanted, and it could see for itself which ads were clicked. Snap, the company behind the Snapchat app, had much less of both. Its ads ran in an app on other companies' phones. To aim them and to show that they worked, it relied on an identification code that Apple's iPhones shared with apps. In April 2021 Apple changed that with iOS 14.5: every app now had to ask users whether it could track them, and most said no. Meta was hit by the same rules [in its 2022 slump](/articles/meta-metaverse-slump-2022). Snap was smaller and had no profit to absorb the blow:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["SNAP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2019-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)

# revenue and operating income in billions of dollars per year
years = income[["Revenue", "Operating Income"]].loc["2019":"2025"] / 1e9

# daily share price against the S&P 500, both = 100 at Snap's record close of 24 September 2021
prices = Toolkit(["SNAP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-04", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")
close = prices.get_historical_data()["Close"][["SNAP", "Benchmark"]]
rebased = close / close.loc["2021-09-24"] * 100
```
{% endcapture %}
{% include ft-chart.html id="gad-snap" src="/assets/data/article-charts.json" label="Share price of Snap against the S&P 500, 4 January 2021 to 31 December 2025, and its revenue and operating income, 2019 to 2025" code=code_then_now mcp="What were the yearly revenue and operating income of Snap (SNAP) from 2019 to 2025, and its closing price and that of the S&P 500 (^GSPC) on 24 September 2021 and 31 December 2025?" %}

**At the end of 2025 Snap's shares were about 90% below their record of September 2021, while the S&P 500 had risen by about half.** The fall came in steps. In October 2021 Snap said Apple's changes had disrupted its ads, and the shares lost about a quarter the next day.[^snap] In May 2022 it warned that the advertising market had worsened faster than expected, and they fell by 43% in a day.[^snap-8k] Snap's revenue kept growing in most years after that, but it did not make an operating profit in any year up to 2025.

Both companies sold ads to the same advertisers. The difference was who controlled the information that made those ads worth paying for. Google owned the search box and the click, while Snap depended on rules set by the company that made the phone. A professional looking at an ad business would first ask who controls that information, and then follow the margin and the growth of ad revenue next to the share price.

[^ipo]: [CNN Money, "Google slashes IPO", 18 August 2004](https://money.cnn.com/2004/08/18/technology/googleipo/index.htm){:target="_blank"}
[^ruling]: [NPR, "Google loses massive antitrust case over its search dominance", 5 August 2024](https://www.npr.org/2024/08/05/nx-s1-5064624/google-justice-department-antitrust-search){:target="_blank"}
[^alphabet]: [Larry Page, "G is for Google", Google blog, 10 August 2015](https://blog.google/alphabet/google-alphabet/){:target="_blank"}
[^cuts]: [Sundar Pichai, "A difficult decision to set us up for the future", Google blog, 20 January 2023](https://blog.google/inside-google/message-ceo/january-update/){:target="_blank"}
[^bard]: [NPR, "Google shares drop $100 billion after its new AI chatbot makes a mistake", 9 February 2023](https://www.npr.org/2023/02/09/1155650909/google-chatbot--error-bard-shares){:target="_blank"}
[^remedies]: [NPR, "In a major antitrust ruling, a judge lets Google keep Chrome but levies other penalties", 2 September 2025](https://www.npr.org/2025/09/02/nx-s1-5478625/google-chrome-doj-antitrust-ruling){:target="_blank"}
[^snap]: [CNBC, "Snap shares fall after the company reports third-quarter earnings", 21 October 2021](https://www.cnbc.com/2021/10/21/snap-earnings-q3-2021.html){:target="_blank"}
[^snap-8k]: [Snap, Form 8-K, 23 May 2022 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0001564408/000119312522157565/d516472d8k.htm){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Google, renamed Alphabet in 2015 (ticker GOOGL), for 2004 to 2025, its revenue by type for 2015 to 2025, and the yearly accounts of Snap (SNAP) for 2019 to 2025 are from FinancialModelingPrep. Daily closing prices of Alphabet's class A shares from 19 August 2004 and of Snap from 4 January 2021, both to 31 December 2025, and of the S&P 500 (^GSPC) over the same periods, are from Yahoo Finance. The events follow CNN Money, NPR, CNBC, Google's own announcements and Snap's filing.

**How the series is built:** both companies' years are calendar years. Operating income is revenue minus the costs of running the business, before interest and tax. Advertising revenue is Google properties plus Google Network Members' properties in 2015, and Search and other, YouTube ads and Google Network from 2018. Prices are closing prices adjusted for the splits of 2014 and 2022 and without dividends; Alphabet paid its first dividend in June 2024 and Snap paid none.

**What I did to it:** Google's share price is set to 100 at its first close on 19 August 2004 and the S&P 500 at 18 August 2004; in the chatbot chart both are set to 100 on 29 November 2022; Snap and the S&P 500 are set to 100 on Snap's record close of 24 September 2021. Revenue was $3.19 billion in 2004, $74.99 billion in 2015 (23.5 times 2004) and $402.84 billion in 2025 (126 times 2004). It grew 31.3% in 2008 and 8.5% in 2009. The operating margin was 20.1% in 2004, 35.4% in 2010, 20.1% in 2018, 32.1% in 2024 and 32.0% in 2025. Advertising was $67.39 billion in 2015 (89.9% of revenue) and $294.69 billion in 2025 (73.2%). Search and other was $162.45 billion in 2022 and $224.53 billion in 2025 (+38.2%); Network fell from $32.78 billion to $29.79 billion. The share price fell 65.3% from 6 November 2007 to 24 November 2008, against 44.0% for the S&P 500 over the same days, closed above its 2007 peak again on 24 September 2012, fell 7.7% on 8 February 2023, rose 9.1% on 3 September 2025, and ended 2025 at 124.7 times its first close (S&P 500 6.25 times) and 3.29 times its close of 29 November 2022 (S&P 500 1.73 times). Snap closed at $83.11 on 24 September 2021, fell 26.6% on 22 October 2021 and 43.1% on 24 May 2022, and ended 2025 at $8.07 (-90.3%; S&P 500 +53.6%).

**Limits:** FinancialModelingPrep's figures can differ a little from the companies' own presentation. Revenue for 2012 and 2013 leaves out Motorola Mobility, which Google later reported as a discontinued business. The margin of 2004 is held down by one-off costs around the listing. Google reported no split of its revenue by type in the form used here before 2015, so the share of ads before then rests on its own statements. The court's figure for the default payments covers all partners, not Apple alone.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Hal Varian (2007), "[Position auctions](https://doi.org/10.1016/j.ijindorg.2006.10.002){:target="_blank"}", International Journal of Industrial Organization, the economics of the ad auction by Google's chief economist; and Benjamin Edelman, Michael Ostrovsky and Michael Schwarz (2007), "[Internet Advertising and the Generalized Second-Price Auction](https://doi.org/10.1257/aer.97.1.242){:target="_blank"}", American Economic Review.

{% include ft-charts-script.html %}
