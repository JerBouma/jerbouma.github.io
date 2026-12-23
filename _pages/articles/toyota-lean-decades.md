---
title: "Toyota's Lean Decades: How It Overtook General Motors"
seo_title: "Toyota's Rise to the Largest Carmaker: Margins and Shares"
date: 2029-08-07 15:00:00 +0200
last_modified_at: 2028-06-13
permalink: /articles/toyota-lean-decades
excerpt: "Through the 2000s Toyota kept about 9 yen of every 100 in sales as operating profit, while Ford kept less than 2 cents of each dollar. In 2008 Toyota passed General Motors as the largest carmaker, in the year it made its first operating loss since 1938."
description: "How Toyota became the largest carmaker: lean production, margins against Ford and GM from 1989, revenue almost doubled in seven years, and the 2008 loss."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For most of the 20th century General Motors was the largest carmaker in the world. Toyota took that place from it with a way of running a factory that Detroit had seen up close and never managed to copy."
cover:
  image: /assets/images/articles/toyota-lean-decades/cover.jpg
  alt: "A large museum hall seen from above, with machines and car bodies along a blue floor and a red car body hanging in a white assembly frame on the right."
  credit: "The assembly and painting hall of the Toyota Commemorative Museum of Industry and Technology in Nagoya, photo by Sharon Hahn Darlin, March 2019, CC BY 2.0, cropped (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:%E7%B5%84%E7%AB%8B_%E5%A1%97%E8%A3%85_(32355229337).jpg"
  position: "65% 40%"
  creator: "Sharon Hahn Darlin"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On 21 January 2009 General Motors said it had sold 8.35 million cars and trucks around the world in 2008. Toyota had sold 8.97 million, and for the first time in 77 years GM was no longer the largest carmaker in the world.[^gm] Neither company made much of it. GM was living on a government loan by then, and a month earlier Toyota had told investors that it expected its first operating loss since 1938.[^loss]

How did a company from Aichi in Japan, which had sold its first cars in America in the late 1950s, end up ahead of GM? Through the 2000s Toyota earned far more on every car it sold than Ford and GM did, and it used that money to build factories around the world while Detroit was cutting. The figures here are Toyota's accounts from 1989, those of Ford and General Motors, and the share prices of Toyota and Ford in New York from 1990.

## The Factory Detroit Came to Study

Toyota's advantage was in the way it made cars. Taiichi Ohno, its production chief after the war, built a system in which parts arrived at the line only when they were needed, so that hardly any stock was lying around. Any worker could also stop the line when something went wrong. Mistakes got fixed where they happened, which is cheaper than fixing them at the end of the line or after a customer finds them.

GM saw the system from the inside. In 1984 the two companies opened a joint factory in Fremont, California, called NUMMI, in a plant GM had closed two years earlier. Toyota ran the floor, largely with the workers GM had laid off, and within a few years the plant was building cars of far higher quality than GM's other plants.[^nummi] Researchers at MIT studied car factories around the world and, in a 1990 book, called Toyota's way of working lean production. The name stuck. GM did not manage to bring it to the rest of its plants, and the 1990s gave it little reason to try.

## A Strong Yen Ate the Margin

The early 1990s were Toyota's hardest years before the financial crisis. Japan's stock and property bubble burst in 1990, and its home market stopped growing. The yen grew stronger year after year, and in the spring of 1995 a dollar bought fewer than 80 yen, so every car Toyota built in Japan and sold in America earned it fewer yen.

The operating margin is the share of sales left as profit after the cost of making and selling the cars and running the company, before interest and tax. In the years the yen climbed, Toyota's fell to its lowest level before the financial crisis:

{% capture code_margin %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

toolkit = Toolkit(["7203.T", "F", "GM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

# operating income as a share of revenue, per ticker and fiscal year
margin = {}
for ticker in ["7203.T", "F", "GM"]:
    statement = income.loc[ticker].T.astype(float)
    statement.index = statement.index.astype(str)
    margin[ticker] = statement["Operating Income"] / statement["Revenue"]
margin = pd.DataFrame(margin)

# the annual data repeats Toyota's year from April 2004 for the year from April 2003: rebuild it from its four quarters
quarterly = Toolkit(["7203.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-01-01", end_date="2004-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")
quarters = quarterly.get_income_statement().T.astype(float)
quarters.index = quarters.index.astype(str)
year = quarters.loc["2003Q2":"2004Q1"]
margin.loc["2003", "7203.T"] = year["Operating Income"].sum() / year["Revenue"].sum()

margin = margin.loc["1989":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="tld-margin" src="/assets/data/article-charts.json" label="Operating margin of Toyota, Ford and General Motors per fiscal year, 1989 to 2010 and 1989 to 2025" code=code_margin mcp="What was the operating margin of Toyota (7203.T), Ford (F) and General Motors (GM) in each fiscal year from 1989 to 2025?" %}

**In the first half of the 1990s Toyota kept about 2 yen of every 100 in sales as operating profit, and Ford earned far more on its sales than Toyota did.** Lean production did not protect Toyota from its currency. Ford, on the other hand, had the American boom in pickups and sport utility vehicles behind it, and those were the most profitable cars on the road.

Toyota's answer was to build where it sold. It had opened its first large American plant, in Georgetown, Kentucky, in 1988, and in the 1990s it added more factories in North America and Europe. A car made in Kentucky and sold in Ohio earns the same dollars whatever the yen does. Next to that, Toyota moved up the price ladder: Lexus, the luxury brand it launched in America in 1989, sold cars made at Toyota's costs for German prices.

## Twice the Sales in Seven Years

From 2001 the tables turned, and Toyota's margin rose above Ford's. A price war of discounts with GM ate Ford's profits, and later in the decade rising petrol prices turned buyers away from its large trucks. GM carried the pension and health care costs of hundreds of thousands of retired workers. Toyota had small cars that used little fuel, the Prius hybrid that it first sold in Japan at the end of 1997, and the money to keep building:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["7203.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# the annual data repeats the year from April 2004 for the year from April 2003: rebuild it from its four quarters
quarterly = Toolkit(["7203.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-01-01", end_date="2004-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")
quarters = quarterly.get_income_statement().T.astype(float)
quarters.index = quarters.index.astype(str)
income.loc["2003", "Revenue"] = quarters.loc["2003Q2":"2004Q1", "Revenue"].sum()

# revenue in trillions of yen per fiscal year from April to March, labelled by the year in which it starts
revenue = income["Revenue"].loc["1989":"2024"] / 1e12
```
{% endcapture %}
{% include ft-chart.html id="tld-revenue" src="/assets/data/article-charts.json" label="Revenue of Toyota in trillions of yen per fiscal year from April to March, 1989 to 2010 and 1989 to 2024" code=code_revenue mcp="What was the revenue of Toyota (7203.T) in yen in each fiscal year from 1989 to 2024?" %}

**Toyota's revenue almost doubled in seven years, from about ¥13 trillion in the year to March 2001 to ¥26 trillion in the year to March 2008.** Over those years it kept close to 9 yen of every 100 in sales as operating profit, while Ford kept less than 2 cents of each dollar and made a net loss in four of those years. A company that earns that much more on each car can pay for new plants, new models and its dealers out of its own pocket, and Toyota did all three.

In the first three months of 2007 Toyota sold more cars than GM for the first time, and it finished that year just a few thousand vehicles behind. The first full year ahead came in 2008. Ford had borrowed against its factories two years earlier to get through the downturn it saw coming, a story told in [How Ford Avoided a Bailout](/articles/ford-2006-loan).

## The Crown Came With a Loss

Toyota took the top place at the worst possible moment. In the autumn of 2008, after the fall of Lehman Brothers, car sales in America and Europe collapsed, and the yen rose again as investors looked for safety. Toyota had built its factories for a market that kept growing, and they now stood partly idle.

**In the year from April 2008 Toyota's revenue fell by more than a fifth and it lost ¥437 billion.** For a company that had not made an operating loss since 1938, that was a shock, and in June 2009 the founding family took back the top job when Akio Toyoda became president. Within months the company was recalling millions of cars over accelerators that stuck, which is a story of its own: [Toyota's 2010 recall](/articles/toyota-recall-2010). The lean way of working came through both, and in the year from April 2024 Toyota kept 10 yen of every 100 in sales as operating profit, more than in any year of the 2000s.

## Investors Saw It Before the Sales Did

The share prices had shown the gap between Toyota and Detroit years before the sales figures caught up:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes of Toyota and Ford in New York and the S&P 500, fetched one year at a time
parts = []
for year in range(1989, 2026):
    daily = Toolkit(["TM", "F"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=f"{year}-01-01", end_date=f"{year}-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(daily.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close = close[~close.index.duplicated()]
close.index = close.index.astype(str)

# 29 December 1989, the last close of 1989, set to 100
price = close / close.loc["1989-12-29"] * 100
```
{% endcapture %}
{% include ft-chart.html id="tld-price" src="/assets/data/article-charts.json" label="Daily closing price of Toyota and Ford in New York and the S&P 500 with 29 December 1989 set to 100, 1990 to 2010 and 1990 to 2025" code=code_price mcp="What were the closing prices of Toyota (TM), Ford (F) and the S&P 500 (^GSPC) on 29 December 1989, 4 January 2007, 31 December 2008, 31 December 2010 and 31 December 2025?" %}

**At its peak before the financial crisis, in January 2007, a Toyota share was worth almost four times its price at the end of 1989, while Ford's was back where it had started.** Even so, Toyota had only kept pace with the S&P 500 over those years, and by March 2009 the crisis had taken more than half of its value. In November 2008 Ford's shares were worth less than a fifth of their price at the end of 1989.

Being the largest carmaker did not make Toyota a great share to own. On 31 December 2025 it was worth about six times its price at the end of 1989, while the S&P 500 had risen about nineteen times.

## Then and Now: BYD Passed Tesla

BYD, a Chinese battery maker that started making cars in 2003, came after Tesla the way Toyota came after GM, and in a much shorter time. It makes its own batteries and many of its own parts, sells cheaper cars than Tesla does and builds plug-in hybrids next to fully electric cars. In 2024 its revenue passed Tesla's for the first time:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# BYD's accounts converted from yuan to dollars, Tesla's in dollars
byd = Toolkit(["BYDDY"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", convert_currency=True, enforce_source="FinancialModelingPrep")
tesla = Toolkit(["TSLA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2017-01-01", end_date="2025-12-31", enforce_source="FinancialModelingPrep")

byd_income = byd.get_income_statement().T.astype(float)
tesla_income = tesla.get_income_statement().T.astype(float)

# revenue and net income in billions of dollars, 2019 to 2025
money = pd.DataFrame(
    {
        "BYD revenue": byd_income["Revenue"] / 1e9,
        "Tesla revenue": tesla_income["Revenue"] / 1e9,
        "BYD net income": byd_income["Net Income"] / 1e9,
        "Tesla net income": tesla_income["Net Income"] / 1e9,
    }
)
money.index = money.index.astype(str)
money = money.loc["2019":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="tld-then-now" src="/assets/data/article-charts.json" label="Revenue and net income of BYD and Tesla in billions of dollars, 2019 to 2025" code=code_then_now mcp="What were the revenue and net income of BYD (BYDDY) and Tesla (TSLA) in dollars in each year from 2019 to 2025?" %}

**BYD's revenue went from about $18 billion in 2019 to $108 billion in 2024, past Tesla's $98 billion.**[^byd] About a fifth of that came from making phones and parts for other companies, though, and on cars alone BYD was still behind Tesla that year.[^fortune] Its lead also came just as the market turned against it, as Toyota's had. A price war among China's carmakers cut BYD's net income by about a fifth in 2025, and Tesla's fell further.

Being the largest is a matter of size, and both companies show that it says little about what a business earns. The margin told Toyota's story first, as it rose years before the sales figures and fell the moment the market turned. At a carmaker I would watch how the operating margin compares with that of its rivals, and whether the money it earns goes into plants for a market that keeps growing or one that might not.

[^gm]: [NBC News, "General Motors fell behind Toyota in 2008", 21 January 2009](https://www.nbcnews.com/news/amp/wbna28771215){:target="_blank"}
[^loss]: [PBS NewsHour, "Toyota Projects First Operating Loss in 71 Years", 22 December 2008](https://www.pbs.org/newshour/economy/business-july-dec08-toyota_12-22){:target="_blank"}
[^nummi]: [This American Life, "NUMMI (2015)", episode 561, 17 July 2015](https://www.thisamericanlife.org/561/nummi-2015){:target="_blank"}
[^fortune]: [Fortune, "BYD's total revenue overtakes Tesla, but it still has a way to go to top the EV sector", 25 March 2025](https://fortune.com/asia/2025/03/25/byd-tesla-total-revenue-but-still-way-to-go-top-ev-sector/){:target="_blank"}
[^byd]: [NBC News (CNBC), "Chinese EV giant BYD outpaces Tesla with annual sales of more than $100 billion", 25 March 2025](https://www.nbcnews.com/business/autos/chinese-ev-giant-byd-outpaces-tesla-annual-sales-100-billion-rcna198027){:target="_blank"}

### Data and method

**Source:** the annual accounts of Toyota (ticker 7203.T) from the fiscal year that started in April 1989, of Ford (F) from 1985 and of General Motors (GM) from 2008, the accounts of BYD (BYDDY) and Tesla (TSLA) from 2019, and the daily share prices of Toyota (TM) and Ford in New York and the S&P 500 (^GSPC) from 1989. All of these are from FinancialModelingPrep. The 2008 sales race follows NBC News of 21 January 2009, Toyota's loss warning PBS NewsHour of 22 December 2008, NUMMI This American Life, and BYD's revenue against Tesla's CNBC and Fortune of 25 March 2025.

**How the series is built:** Toyota's fiscal year runs from 1 April to 31 March and is shown under the year in which it starts, so 2008 is April 2008 to March 2009; Ford, GM, BYD and Tesla report calendar years. Operating margin is operating income as a share of revenue; revenue and operating income include each company's lending arm. Toyota's figures are in yen. BYD's are converted from yuan to dollars at the exchange rates of each year. Toyota's share price is its American depositary share in New York, in dollars, which moves with both its Tokyo price and the yen. Prices are adjusted for splits and leave out dividends; the S&P 500 is a price index.

**What I did to it:** the annual data repeats Toyota's year from April 2004 for the year from April 2003, so that year is rebuilt from its four quarters (¥17.34 trillion of revenue and a margin of 9.4%). Toyota's operating margin was 7.0% in 1989, averaged 2.4% from 1991 to 1995 and 8.7% from 2001 to 2007, against 1.4% for Ford over 2001 to 2007. It was -3.7% in the year from April 2008 and 10.0% in the year from April 2024; Ford's was 2.8% and GM's 6.8% in 2024. Revenue went from ¥13.37 trillion in the year from April 2000 to ¥26.29 trillion in the year from April 2007, ¥20.53 trillion in the year from April 2008 and ¥48.04 trillion in the year from April 2024; net income was a loss of ¥436.9 billion in the year from April 2008. Prices are set to 100 on 29 December 1989: Toyota peaked at 390.8 on 4 January 2007, stood at 185.6 at the end of 2008 and at 607.3 on 31 December 2025; Ford's low was 15.7 on 19 November 2008 and it closed 2025 at 163.6; the S&P 500 was at 1,937.0. BYD's revenue was $18.5 billion in 2019, $108.0 billion in 2024 and $107.5 billion in 2025, against $97.7 billion and $94.8 billion for Tesla; its net income fell from $5.6 billion to $4.4 billion in 2025, and Tesla's from $7.1 billion to $3.8 billion.

**Limits:** General Motors before 2008 is not in the data, because the old company went bankrupt in June 2009, so its losses of the 2000s are not shown. Toyota's operating loss of the year to March 2009 was its first since 1938 by its own count; its accounts here start in 1989. The sales race between the carmakers is counted in vehicles, which the accounts do not hold. Price lines leave out dividends, which understates what a shareholder earned on every line.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Toyota, "[Toyota Production System](https://global.toyota/en/company/vision-and-philosophy/production-system/){:target="_blank"}", the company's own description of just-in-time production and of stopping the line when something goes wrong. Toyota, "[75 Years of Toyota](https://www.toyota-global.com/company/history_of_toyota/75years/text/index.html){:target="_blank"}" (2012), its history of the company, with chapters on its plants in North America.

{% include ft-charts-script.html %}
