---
title: "Disney's Pixar and Marvel Deals: Shares Rose Sixfold by 2019"
seo_title: "Disney's Acquisitions: Pixar, Marvel, Lucasfilm and Fox"
date: 2029-02-20 15:00:00 +0100
last_modified_at: 2028-02-22
permalink: /articles/disney-pixar-marvel
excerpt: "Between 2006 and 2012 Disney bought Pixar, Marvel and Lucasfilm for about $15 billion, and by the end of 2019 its shares were worth six times as much as when Bob Iger took over. Then it paid $71 billion for most of Fox."
description: "Disney's Pixar, Marvel, Lucasfilm and Fox deals: shares up sixfold from 2005 to 2019, and what the $71 billion Fox purchase did to goodwill, debt and margins."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In 2005 Disney's own animators had gone years without a hit, and the studio that made its best films was about to walk away. The new chief executive decided to buy what Disney could no longer make."
cover:
  image: /assets/images/articles/disney-pixar-marvel/cover.jpg
  alt: "A black and white photo of a low white studio building behind a large tree, a flagpole, hedges and a lawn with a pergola, on the Walt Disney Studios lot in Burbank."
  credit: "Walt Disney Studios, Casting Building, Burbank, photo by Tavo Olmos for the Historic American Buildings Survey, public domain (Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Northeast_contextual_view,_facing_southwest_-_Walt_Disney_Studios,_Casting_Building,_Alameda_Avenue_and_Buena_Vista_Street,_Burbank,_Los_Angeles_County,_CA_HABS_CA-2639-C-13.tif"
  position: "50% 50%"
  creator: "Tavo Olmos"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 24 January 2006 Disney agreed to buy Pixar, the studio in Emeryville, California, that had made Toy Story, Finding Nemo and The Incredibles, for about $7.4 billion in Disney shares.[^pixar] For more than a decade Disney had released Pixar's films and shared in their profits, while its own animation studio, the one Walt Disney had founded, made films that fewer and fewer people went to see. Steve Jobs, who ran Apple and owned half of Pixar, was paid in Disney shares and joined Disney's board.

Can a company buy the creativity it has lost? Over the next 13 years Disney tried it four times: Pixar, then Marvel, then Lucasfilm, and finally most of 21st Century Fox. The first three were small next to Disney and gave it characters that it turned into films, theme park rides and toys for years. The fourth cost more than the other three together, and it changed the balance sheet in a way the earlier ones never did. To follow the deals I use Disney's share price, set against the S&P 500 index of large US companies, and its annual and quarterly accounts for the financial years 2000 to 2025.

## Disney Bought the Studio It Could Not Match

Disney and Pixar had worked together since 1991. Pixar made the films, and Disney paid for half of them, released them and took half the profits. By 2004 that deal was close to its end, and Jobs and Disney's chief executive, Michael Eisner, had fallen out so badly that Pixar stopped negotiating and said it would look for another distributor. When Bob Iger took over from Eisner in October 2005, one of the first things he did was call Jobs.

Instead of a new distribution deal, Iger offered to buy the whole company. Pixar's leaders, Ed Catmull and John Lasseter, were put in charge of Disney's own animation studio as well, so the people who had made Pixar's films would also run the studio that had been losing to them. The market took it calmly: on the day after the announcement Disney's shares barely moved.

Here is how Disney's shares did against the market from Iger's first day:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Disney and the S&P 500, fetched two years at a time
parts = []
for year in range(2004, 2026, 2):
    toolkit = Toolkit(["DIS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{year + 1}-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)
close = close[~close.index.duplicated()]

# 30 September 2005, the last close before Bob Iger became chief executive, set to 100
price = close.loc["2005-09-30":"2025-12-31"]
price = price / price.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="dpm-price" src="/assets/data/article-charts.json" label="Daily closing price of Disney and the S&P 500 with 30 September 2005 set to 100, to 31 December 2019 and to 31 December 2025" code=code_price mcp="What were the closing prices of Disney (DIS) and the S&P 500 (^GSPC) on 30 September 2005, 24 January 2006, 31 August 2009, 30 October 2012, 20 March 2019, 31 December 2019 and 31 December 2025?" %}

**From Iger's first day to the end of 2019, Disney's shares rose sixfold, while the S&P 500 rose about two and a half times.** Most of that rise came before the Fox purchase was completed in March 2019. Buying Pixar did not cause all of it, but it set the pattern for the deals that followed: Disney bought a company with characters people loved and a team that knew how to make more of them, and then used those characters in every part of the business.

## The Characters Were Worth More Than the Films

In August 2009, with the economy only just out of the financial crisis, Disney agreed to pay about $4 billion for Marvel.[^marvel] Marvel owned thousands of comic book characters, but it had sold the film rights to the best known of them years before, Spider-Man to Sony and the X-Men to Fox. With the characters it had left, among them Iron Man, Thor and Captain America, it had only just begun to make films of its own. Three years later Disney paid about the same again for Lucasfilm, George Lucas' company and the owner of Star Wars, and announced a new Star Wars film for 2015.[^lucas] Lucas took half his price in Disney shares.

After each announcement Disney's shares fell a little, by 3% for Marvel and 2% for Lucasfilm. Investors were not convinced at first. These were small purchases for a company of Disney's size, though, and that shows on its balance sheet. The place to look is goodwill, the part of a price paid above the value of the assets that can be counted one by one. Here it is next to Disney's total equity, the part of the company that on paper belongs to its shareholders:

{% capture code_goodwill %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["DIS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2006-01-01", end_date="2025-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T
balance.index = balance.index.astype(str)

# goodwill and total equity at the end of each quarter, in billions of dollars
goodwill = balance.loc["2006Q1":"2025Q4", ["Goodwill", "Total Equity"]] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="dpm-goodwill" src="/assets/data/article-charts.json" label="Goodwill and total equity of Disney in billions of dollars at the end of each quarter, 2006 to 2025" code=code_goodwill mcp="What were the goodwill and total equity of Disney (DIS) at the end of each quarter from 2006 to 2025?" %}

**Pixar, Marvel and Lucasfilm together added about $10 billion of goodwill, a small step on a balance sheet that kept growing.** What Disney bought was worth far more to Disney than to anyone else, because it could put a character in a film, then in a theme park, on a lunchbox and in a television series. The Avengers and the new Star Wars films that followed were among the biggest films of the decade.

## Fox Was a Different Kind of Deal

In December 2017 Rupert Murdoch agreed to sell Disney most of 21st Century Fox: the film studio, the television studios, channels such as FX and National Geographic, a large Indian television business and Fox's stake in the streaming service Hulu. Comcast then made a higher offer in cash, and in June 2018 Disney raised its own to about $71 billion, half in cash and half in shares.[^fox] The purchase was completed in March 2019, and eight months later Disney launched its own streaming service, Disney+, with Fox's films and series in its library.[^plus]

This time the size was different. By the end of fiscal 2019 goodwill had gone from $31 billion to $80 billion, an increase almost five times as large as what the three earlier deals had added together. Disney borrowed to pay the cash half, so its debt more than doubled, and the shares it issued raised the number of Disney shares by about a fifth. The deal also brought the film rights to the X-Men back to Marvel. The balance sheet can't show whether Disney paid too much for all of it. That only shows in the profits of the years after.

## Revenue Rose, the Margin Did Not

Between fiscal 2006 and fiscal 2018 Disney's revenue rose by three quarters, and its operating income, the profit before interest and tax, almost tripled. Fox added revenue at once, but it also added large costs, and Disney spent heavily on Disney+ while the new service was losing money. Then, a year after Fox joined, the pandemic closed Disney's theme parks and the cinemas its films played in.

Disney counts in fiscal years that end around 30 September, and over those years its revenue and operating income moved like this:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["DIS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2000-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T
income.index = income.index.astype(str)

# revenue and operating income per fiscal year, in billions of dollars
revenue = income.loc["2000":"2025", ["Revenue", "Operating Income"]] / 1e9
margin = income["Operating Income"] / income["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="dpm-revenue" src="/assets/data/article-charts.json" label="Revenue and operating income of Disney in billions of dollars per fiscal year, 2000 to 2025" code=code_revenue mcp="What were the revenue, operating income and operating margin of Disney (DIS) in each fiscal year from 2000 to 2025?" %}

**In fiscal 2018 Disney kept a quarter of its revenue as operating income, and in fiscal 2025 it kept less than 15%.** That share is called the operating margin. The pandemic explains the worst years but not the years after it, when the parks were full again. The data can't separate Fox from the cost of building Disney+, because the two came at the same time and for the same reason: Disney bought Fox to fill the service. My reading is that Fox was as much a bet on streaming as the purchase of a studio, and that the lower margin is part of what it cost.

The shares tell the same story. They reached a record in March 2021 and lost about 60% in the two and a half years after it. At the end of 2025 they were still below where they had ended 2019, and they had fallen behind the S&P 500 since Iger's first day.

## Then and Now: AT&T Bought Time Warner and Gave It Away

Disney was not the only company that bought a studio to compete in streaming. In October 2016 AT&T, the American telephone company, agreed to buy Time Warner, the owner of Warner Bros., HBO and CNN, for about $85 billion.[^att] The US government tried to block it, and the purchase was only completed in June 2018. Less than three years later AT&T agreed to split the business off, hand it to its own shareholders and merge it with Discovery. That was completed in April 2022.[^wbd]

AT&T's share price against the S&P 500 from the last close before the deal was announced to the last before WarnerMedia was spun off, and its goodwill and debt:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of AT&T and the S&P 500, fetched two years at a time
parts = []
for start, end in [("2016-01-01", "2017-12-31"), ("2018-01-01", "2019-12-31"), ("2020-01-01", "2021-12-31"), ("2022-01-01", "2022-04-08")]:
    toolkit = Toolkit(["T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# 21 October 2016 set to 100, to 8 April 2022
price = close.loc["2016-10-21":"2022-04-08"]
price = price / price.iloc[0] * 100

# goodwill and total debt at the end of 2014 to 2022, in billions of dollars
toolkit = Toolkit(["T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2014-01-01", end_date="2022-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
balance = toolkit.get_balance_sheet_statement().T
balance.index = balance.index.astype(str)
goodwill_and_debt = balance.loc["2014":"2022", ["Goodwill", "Total Debt"]] / 1e9
```
{% endcapture %}
{% include ft-chart.html id="dpm-then-now" src="/assets/data/article-charts.json" label="Daily closing price of AT&T and the S&P 500 with 21 October 2016 set to 100, to 8 April 2022, and AT&T's goodwill and total debt in billions of dollars, 2014 to 2022" code=code_then_now mcp="What were the closing prices of AT&T (T) and the S&P 500 (^GSPC) on 21 October 2016, 14 June 2018 and 8 April 2022, and AT&T's goodwill and total debt at the end of each year from 2014 to 2022?" %}

**By the time it gave Time Warner away, AT&T's shares had lost about a third of their value, while the S&P 500 had doubled.** AT&T had no theme parks or toy business to put Warner's stories into, and it was already carrying the debt of its earlier purchase of DirecTV. With Time Warner its goodwill rose by more than $40 billion, and by the end of 2021 its debt was close to $200 billion.

Pixar, Marvel and Lucasfilm were each small next to Disney, and Disney had more uses for them than their sellers did. Fox and Time Warner each cost more than $70 billion and were bought to win a race in streaming. When I look at purchases like these, I would start with two figures: the goodwill it adds against the buyer's equity, and the operating margin in the years after it. The first says how much is riding on the deal, the second whether it is paying off.

[^pixar]: [The Walt Disney Company and Pixar, "Disney to Acquire Pixar", 24 January 2006 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1001039/000119312506010897/dex991.htm){:target="_blank"}
[^marvel]: [The Walt Disney Company, press release on the agreement to acquire Marvel Entertainment, 31 August 2009 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1001039/000119312509184500/dex991.htm){:target="_blank"}
[^lucas]: [The Walt Disney Company, press release on the agreement to acquire Lucasfilm, 30 October 2012 (SEC filing)](https://www.sec.gov/Archives/edgar/data/1001039/000119312512441509/d429302dex991.htm){:target="_blank"}
[^fox]: [The Walt Disney Company, Form 8-K with the revised agreement to acquire 21st Century Fox for $71.3 billion in cash and stock, 20 June 2018](https://www.sec.gov/Archives/edgar/data/1001039/000095015718000744/0000950157-18-000744.txt){:target="_blank"}
[^plus]: [Disney+, "Disney+ Lifts Off, Ushering in a New Era of Entertainment from The Walt Disney Company", 12 November 2019](https://press.disneyplus.com/news/dtci-disney-plus-launch){:target="_blank"}
[^att]: [AT&T, Form 8-K on the agreement to acquire Time Warner, 22 October 2016](https://www.sec.gov/Archives/edgar/data/732717/000119312516744400/0001193125-16-744400.txt){:target="_blank"}
[^wbd]: [AT&T, Form 8-K on the completed separation of WarnerMedia and its combination with Discovery, 8 April 2022](https://www.sec.gov/Archives/edgar/data/732717/000119312522101751/0001193125-22-101751.txt){:target="_blank"}

### Data and method

**Source:** the share prices and annual and quarterly accounts of Disney (ticker DIS) and AT&T (T) are from FinancialModelingPrep, the S&P 500 from S&P Dow Jones Indices through the same provider. The prices and dates of the purchases follow the companies' announcements.

**How the series is built:** prices are adjusted for share splits and leave out dividends. Disney's fiscal year ends on the Saturday closest to 30 September; its quarters are labelled by the calendar quarter in which they end. The data names goodwill separately from the first quarter of 2006, so the goodwill chart starts there. Operating income is revenue minus operating costs, before interest and tax, which is lower than the segment operating income Disney reports itself.

**What I did to it:** prices are set to 100 at the last close before Iger became chief executive, 30 September 2005, and for AT&T at the last close before the Time Warner deal, 21 October 2016. Disney closed at 600 on 31 December 2019 against 263 for the S&P 500, and at 472 against 557 on 31 December 2025. Its record close was $201.91 on 8 March 2021, and the low after it $79.32 on 4 October 2023, 60.7% lower. On the first trading day after each announcement Disney's shares moved by -0.3% (Pixar), -3.0% (Marvel) and -1.9% (Lucasfilm). Goodwill was $17.0 billion in the first quarter of 2006 and $27.4 billion at the end of 2012; $31.3 billion at the end of 2018, $75.1 billion after the first quarter of 2019 and $80.3 billion at the end of fiscal 2019. Total debt was $20.9 billion at the end of fiscal 2018 and $62.3 billion at the end of fiscal 2020; diluted shares averaged 1.51 billion in fiscal 2018 and 1.81 billion in fiscal 2020. The operating margin was 12.5% in fiscal 2005, 25.0% in fiscal 2018, 5.8% in fiscal 2020 and 14.6% in fiscal 2025, with revenue of $94.4 billion. AT&T closed at 64 against 210 for the S&P 500 on 8 April 2022.

**Limits:** the accounts don't show what each purchased business earned after it joined Disney, so the effect of each deal is read from the totals. The pandemic, the start of Disney+ and the Fox purchase fall in the same years. Prices leave out dividends, which Disney suspended in 2020 and AT&T paid throughout, so AT&T's return to its shareholders was better than its price alone.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Richard Roll, "[The Hubris Hypothesis of Corporate Takeovers](https://www.jstor.org/stable/2353017){:target="_blank"}", Journal of Business (1986), on why buyers so often pay more than a company is worth. Sara Moeller, Frederik Schlingemann and René Stulz, "[Wealth Destruction on a Massive Scale? A Study of Acquiring-Firm Returns in the Recent Merger Wave](https://doi.org/10.1111/j.1540-6261.2005.00745.x){:target="_blank"}", Journal of Finance (2005), on how the largest purchases lose the buyers' shareholders the most money.

{% include ft-charts-script.html %}
