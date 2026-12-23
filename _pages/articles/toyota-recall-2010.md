---
title: "Toyota's 2010 Recall: Settlements Cost More Than Repairs"
date: 2028-11-07 15:00:00 +0100
last_modified_at: 2027-12-14
permalink: /articles/toyota-recall-2010
excerpt: "Toyota recalled millions of cars in 2009 and 2010 because they could speed up by themselves. Repairing them cost about ¥102 billion. The settlement with owners and the payment to the US government came to ¥215 billion."
description: "The financial impact of Toyota's 2010 recall: ¥102 billion for repairs, ¥215 billion for settlements, and a share price that fell 22% in two weeks."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "Toyota was known for cars that don't break down. Then some of them wouldn't slow down, and the company took its time to say why."
cover:
  image: /assets/images/articles/toyota-recall-2010/cover.jpg
  alt: "The footwell of a car with three black pedals and a grey carpet floor mat that ends just below them."
  credit: "The pedals and floor mat of a car, here a Subaru Legacy from 2007, Tckma, public domain (Wikimedia Commons), cropped"
  link: "https://commons.wikimedia.org/wiki/File:Pedal_Locations_in_2007_Subaru_Legacy.jpg"
  position: "50% 45%"
  creator: "Tckma"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 2009 a Lexus dealer near San Diego lent a car to Mark Saylor, an officer of the California Highway Patrol. He was driving it with his wife, his daughter and his brother-in-law when it sped up and would not slow down. [All four died](https://pressroom.toyota.com/lexus-es-350-accident-investigation/){:target="_blank"}. The car had a rubber floor mat that was made for another model, and it had most likely trapped the accelerator pedal.

Toyota, which owns Lexus, recalled millions of cars in the months that followed and had to explain itself to the US Congress. What does it cost a carmaker when people no longer trust its cars? For Toyota the answer is spread over five years, from the repairs in the garage to a deal with prosecutors in New York, and part of what went wrong in those years had nothing to do with the recall at all.

## Toyota Stopped Selling Its Best Cars

Until then Toyota had a reputation that other carmakers could only envy. Every worker on its production lines may stop the line when something looks wrong, so that a fault doesn't travel on to the next car. Business schools teach it, and it helped to make Toyota the largest carmaker in the world.

The floor mats came first, in the autumn of 2009. Then, in January 2010, there was a second problem that had nothing to do with mats: some pedals could stick when you pressed them, or come back slowly. Toyota recalled 2.3 million cars in the United States for it, and five days later it [stopped selling eight models](https://www.nbcnews.com/id/wbna35086922){:target="_blank"} there, including the Camry and the Corolla, and shut down production lines. A dealer couldn't sell you the most popular car in the country.

It got worse in the first week of February. The US transport secretary, Ray LaHood, [told owners to stop driving their cars](https://www.npr.org/2010/02/03/123327167/lahood-backs-off-stop-driving-toyotas-remark){:target="_blank"}, and took it back the same day. In Japan there were complaints about the brakes of the new Prius. This is how investors reacted to all of this, with Honda, which sells to the same customers, next to Toyota:

{% capture code_days %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["7203.T", "7267.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-12-01", end_date="2010-12-31", benchmark_ticker="^N225", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"].dropna()
close.index = close.index.astype(str)

# the last close in Tokyo before the pedal recall was announced is 100
rebased = close / close.loc["2010-01-21"] * 100

# what the fall of the first two weeks took off the value of the company, in trillions of yen
statements = Toolkit(["7203.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-01-01", end_date="2010-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().T
income.index = income.index.astype(str)
shares = income.loc["2009", "Weighted Average Shares"]
value_lost = (close.loc["2010-01-21", "7203.T"] - close.loc["2010-02-04", "7203.T"]) * shares / 1e12
```
{% endcapture %}
{% include ft-chart.html id="toy-days" src="/assets/data/article-charts.json" label="Share prices of Toyota and Honda in Tokyo and the Nikkei 225, daily, with 21 January 2010 set to 100, December 2009 to December 2010" code=code_days mcp="What were the closing prices of Toyota (7203.T), Honda (7267.T) and the Nikkei 225 (^N225) on 21 January 2010, 4 February 2010 and 30 December 2010?" %}

**Toyota's shares lost more than a fifth of their value in two weeks, while those of Honda hardly moved.** On the last of those days Toyota itself [estimated the damage](https://past.jamaica-gleaner.com/gleaner/20100205/business/business9.html){:target="_blank"}, repairs and lost sales together, and what the shares had lost was about sixteen times as much.

Were investors that wrong? I don't think so. Nobody knew yet how many cars were affected or what judges would say, and for a company that sells on trust that is a lot not to know. By the end of 2010 the gap with Honda was still there.

## The Grandson of the Founder Went to Washington

In the last week of February Akio Toyoda sat in front of a committee of the US House of Representatives. He had been president for eight months, and his grandfather had founded the company. "All the Toyota vehicles bear my name," he said. "For me, when the cars are damaged, it is as though I am, as well."

He also gave an explanation. Toyota had grown fast for years, and he feared that "[the pace at which we have grown may have been too quick](https://www.govinfo.gov/content/pkg/CHRG-111hhrg58346/html/CHRG-111hhrg58346.htm){:target="_blank"}". Safety should come first, then quality and then volume, and that order had become confused. Decisions about recalls were made in Japan, far away from the people who drove the cars.

Meanwhile the dealers had to get people back into the showroom, and in March Toyota offered loans without interest and, to returning customers, free maintenance. [Sales rose by 41%](https://www.csmonitor.com/Business/2010/0401/Toyota-rebounds-from-recall-induced-sales-slump-as-does-its-Prius){:target="_blank"} in that month compared to a year before. Customers were more forgiving than investors, at least at a discount. That is why the recall is hard to find in the profits:

{% capture code_profit %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# billions of yen per calendar quarter
quarterly = Toolkit(["7203.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2012-12-31", quarterly=True, convert_currency=False, enforce_source="FinancialModelingPrep")
quarters = quarterly.get_income_statement().T / 1e9
quarters.index = quarters.index.astype(str)
net_income_quarters = quarters["Net Income"].loc["2008Q1":"2011Q4"]

# and per fiscal year, named after the year in which it ends (on 31 March)
yearly = Toolkit(["7203.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2026-03-31", convert_currency=False, enforce_source="FinancialModelingPrep")
years = yearly.get_income_statement().T / 1e9
years.index = [str(int(str(year)) + 1) for year in years.index]
net_income_years = years["Net Income"]
revenue_years = years["Revenue"]
```
{% endcapture %}
{% include ft-chart.html id="toy-profit" src="/assets/data/article-charts.json" label="Toyota's net income in billions of yen, per quarter from 2008 to 2011 and per fiscal year from the year to March 2006 to the year to March 2026" code=code_profit mcp="What was the quarterly net income of Toyota (7203.T) in yen from the first quarter of 2008 to the fourth quarter of 2011?" %}

**Even in the first three months of 2010 Toyota made a profit.** The deep losses in the chart are from a year earlier. In the financial crisis people put off buying a new car altogether, and that hurt far more than a recall. After the crisis Toyota had cut its costs so hard that it could absorb the repairs.

It didn't get away with it entirely. Americans bought many more cars in 2010 than in 2009, but Toyota sold about as many [as the year before](https://pressroom.toyota.com/toyota-reports-december-and-2010-sales/){:target="_blank"}. The customers who came back to the market that year went to other brands.

## The Lawyers Cost More Than the Pedals

Many people suspected that there was more to it, a fault in the electronics that Toyota didn't want to admit. The US government asked engineers of NASA to look for one. They [found no electronic cause](https://www.transportation.gov/briefing-room/us-department-transportation-releases-results-nhtsa-nasa-study-unintended-acceleration){:target="_blank"}, which left the mats and the sticking pedals. A jury in Oklahoma later [did hold Toyota liable](https://www.insurancejournal.com/news/national/2013/10/28/309378.htm){:target="_blank"} for a fatal crash in which the lawyers of the victims had blamed the electronics. Toyota disagreed with the verdict and settled.

That was not the end of it. In 2009 Toyota had said in public that the floor mat recall took away the cause of the problem. Its own tests had shown that other models had the same weakness, and people inside the company had hidden the problem of the sticking pedals from the regulator. Toyota [admitted this in 2014](https://www.justice.gov/sites/default/files/opa/legacy/2014/03/19/toyota-def-pros-agr.pdf){:target="_blank"}, as part of a deal in which the US government put off a criminal case. It paid $1.2 billion, at that time [the largest penalty of its kind](https://spectrum.ieee.org/us-fines-toyota-12-billion-and-defers-criminal-prosecution-for-misleading-public-and-regulator-on-safety-issues-){:target="_blank"} for a carmaker. A year earlier it had already settled with owners, who said that their cars had become worth less. Here are both in yen, next to the repairs:

{% capture code_bill %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# billions of yen, from Toyota's annual reports on Form 20-F
bill = pd.Series({"Repairs": 89.0 + 13.1, "Owners": 90.0, "US penalty": 125.0})
legal = bill["Owners"] + bill["US penalty"]

# all recalls and other safety measures, years to 31 March
years = ["2009", "2010", "2011", "2012", "2013", "2014"]
set_aside = pd.Series([159.899, 256.981, 356.749, 237.907, 270.883, 315.574], index=years)
paid = pd.Series([69.812, 89.796, 263.096, 159.344, 180.925, 207.652], index=years)

# the net income of the same years, to compare it with
toolkit = Toolkit(["7203.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2008-01-01", end_date="2014-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")
income = toolkit.get_income_statement().T / 1e9
income.index = [str(int(str(year)) + 1) for year in income.index]
net_income = income["Net Income"]
```
{% endcapture %}
{% include ft-chart.html id="toy-bill" src="/assets/data/article-charts.json" label="Toyota's costs of the recalls of 2009 and 2010 in billions of yen, and what it set aside and paid for all recalls per year to 31 March from 2009 to 2014" code=code_bill mcp="What was the net income of Toyota (7203.T) in yen in each fiscal year from the year ended March 2009 to the year ended March 2014?" %}

**For every yen that went into repairing these cars, about two went to the government and to the owners.** Eric Holder, the US attorney general, had a warning for other carmakers when he announced the deal: a recall may damage a company's reputation, "[but deceiving your customers makes that damage far more lasting](https://spectrum.ieee.org/us-fines-toyota-12-billion-and-defers-criminal-prosecution-for-misleading-public-and-regulator-on-safety-issues-){:target="_blank"}".

Recalls also remained more expensive in the years after. Toyota had become quicker to call cars back, and it began to set money aside for that with every car it sold. That isn't a bad outcome for its customers.

## The Yen Did More Damage Than the Recall

If the recall cost relatively little, why did Toyota have such poor years after it? Toyota makes a large part of its cars in Japan and sells them all over the world. When the yen rises, a Camry that is sold for the same number of dollars brings in fewer yen, and the workers in Japan still have to be paid in yen. In those years the yen kept rising:

{% capture code_yen %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["USDJPY=X"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2005-01-01", end_date="2025-12-31")

# yen per US dollar, last rate of each month
yen = toolkit.get_historical_data(period="monthly")["Close"]["USDJPY=X"]
yen.index = yen.index.astype(str)
yen = yen.loc["2007-01":]
```
{% endcapture %}
{% include ft-chart.html id="toy-yen" src="/assets/data/article-charts.json" label="Yen per US dollar at the end of each month, January 2007 to December 2025" code=code_yen mcp="What was the exchange rate of the Japanese yen per US dollar (USDJPY=X) at the end of June 2007, January 2010, October 2011, December 2013 and December 2025?" %}

Before the financial crisis a dollar bought about 120 yen, and by the autumn of 2011 only 76. Investors all over the world saw the yen as a safe place in bad times, and that made life hard for every exporter in Japan. **In the three years to March 2012 the strong yen took more than ¥800 billion off Toyota's operating profit, far more than everything I could add up for the recall.**

Then came the earthquake and tsunami of March 2011, which left Toyota without parts for months, and in the autumn floods in Thailand closed factories again. So I wouldn't read the profits of these years as the price of the recall.

## The Share Price Came Back With the Yen

Shareholders had to wait three years. The shares were at their lowest in November 2011, and by then Honda had fallen a long way too:

{% capture code_price %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

# daily closes, fetched in blocks of years
blocks = [("2010-01-01", "2014-12-31"), ("2015-01-01", "2025-12-31")]
parts = []
for start, end in blocks:
    toolkit = Toolkit(["7203.T", "7267.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^N225", convert_currency=False, enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)
rebased = close.loc["2010-01-21":] / close.loc["2010-01-21"] * 100

# the first day on which Toyota closed at or above the price from before the recall
later = rebased["7203.T"].loc["2010-01-22":]
back = later[later >= 100].index[0]
```
{% endcapture %}
{% include ft-chart.html id="toy-price" src="/assets/data/article-charts.json" label="Share prices of Toyota and Honda in Tokyo and the Nikkei 225 with 21 January 2010 set to 100, to December 2013 and to December 2025" code=code_price mcp="What were the closing prices of Toyota (7203.T), Honda (7267.T) and the Nikkei 225 (^N225) on 21 January 2010, 24 November 2011, 4 January 2013 and 30 December 2025?" %}

**Toyota was back at its old price in the first days of 2013.** Japan had just elected Shinzo Abe, who wanted a weaker yen and got one. The whole market rose, and Toyota and Honda rose with it. By then there was no longer a gap between the two.

At the end of 2025 Toyota's shares were worth four times as much as before the recall, somewhat behind the Nikkei and far ahead of Honda. In the year to March 2026 the company made a profit of ¥3.8 trillion, against ¥0.2 trillion in the year of the recall.

## Then and Now: General Motors Knew About Its Switch

When the US government announced its deal with Toyota in March 2014, the next case was already there. A month before, General Motors had begun to recall small cars with a weak ignition switch. A heavy key ring or a bump in the road could turn off the engine while driving, and then the airbags didn't work either. People at GM [had known about it for about ten years](https://www.industryweek.com/operations/safety/article/21965935/gm-reaches-settlement-after-criminal-ignition-probe){:target="_blank"}, and the fund that GM set up for the victims linked 124 deaths to it. Its shares and its earnings:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Toolkit

parts = []
for start, end in [("2014-01-01", "2019-12-31"), ("2020-01-01", "2025-12-31")]:
    toolkit = Toolkit(["GM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date=start, end_date=end, benchmark_ticker="^GSPC", enforce_source="FinancialModelingPrep")
    parts.append(toolkit.get_historical_data()["Close"])
close = pd.concat(parts).dropna()
close.index = close.index.astype(str)

# the last close before the first recall is 100
rebased = close.loc["2014-02-12":] / close.loc["2014-02-12"] * 100

statements = Toolkit(["GM"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2016-12-31", enforce_source="FinancialModelingPrep")
income = statements.get_income_statement().T
earnings_per_share = income["EPS Diluted"]
```
{% endcapture %}
{% include ft-chart.html id="toy-then-now" src="/assets/data/article-charts.json" label="General Motors' share price and the S&P 500 with 12 February 2014 set to 100, to December 2015 and to December 2025, and its diluted earnings per share from 2012 to 2016" code=code_then_now mcp="What were the closing prices of General Motors (GM) and the S&P 500 (^GSPC) on 12 February 2014, 15 October 2014, 31 December 2015 and 31 December 2025?" %}

GM had a hard year on the stock market, and its earnings per share fell as it recalled tens of millions of cars for all kinds of problems. They were back above their old level a year later, helped by a large tax benefit. GM got the same kind of deal from the same prosecutors in 2015, and it settled with victims and shareholders as well. **In 2015 the legal side of the ignition switch cost GM [$1.6 billion](https://www.sec.gov/Archives/edgar/data/1467858/000146785816000255/gm201510k.htm){:target="_blank"}, for one small part.** At the end of 2025 its shares were at more than twice their price from before the recall, and the S&P 500 had done a lot better.

These are two companies, both large enough to pay. For a smaller one the same bill could have been the end. When a recall is in the news, the number of cars says little about what it will cost. Volkswagen found that out as well in 2015, when [its diesel cars turned out to cheat on tests](/articles/volkswagen-dieselgate-2015). I would look for when the company first knew, and whether what it told people at that moment was true.

### Data and method

**Source:** the share prices, the indices and the statements of Toyota, Honda and General Motors are from FinancialModelingPrep, and the exchange rate of the yen is from Yahoo Finance. The costs of the recalls and the effect of the yen are in Toyota's annual reports for the years to March [2010](https://www.sec.gov/Archives/edgar/data/1094517/000119312510146673/d20f.htm){:target="_blank"}, [2011](https://www.sec.gov/Archives/edgar/data/1094517/000119312511172686/d20f.htm){:target="_blank"}, [2013](https://www.sec.gov/Archives/edgar/data/1094517/000119312513268044/d498358d20f.htm){:target="_blank"} and [2014](https://www.sec.gov/Archives/edgar/data/1094517/000119312514246159/d678020d20f.htm){:target="_blank"}. The date of GM's first recall is in the [timeline of NPR](https://www.npr.org/2014/03/31/297158876/timeline-a-history-of-gms-ignition-switch-defect){:target="_blank"}, and its costs are in its annual reports.

**How the series is built:** Toyota's fiscal year ends on 31 March, and I name it after the year in which it ends. The Finance Toolkit names it after the year in which most of it falls, so the code adds one. Share prices are adjusted for splits and leave out dividends.

**What I did to it:** prices are set to 100 on the last close before each recall and shown per day, week or month. The value lost in two weeks is the fall in the share price times the average number of shares of that year, ¥2.9 trillion, against Toyota's estimate of up to ¥180 billion. The ¥102 billion for repairs covers the floor mats, the pedals in America and in Europe and China, and the brakes of the Prius: ¥89 billion booked in the year to March 2010 and ¥13.1 billion in the year after it. The effect of the yen is ¥320 billion, ¥290 billion and ¥250 billion in the years to March 2010, 2011 and 2012, as Toyota gives it in its annual reports. The ¥215 billion is the charge of ¥90 billion for the settlement with owners, which also covers some other claims about the recalls, and the payment of ¥125 billion.

**Limits:** the repairs are what Toyota booked up to March 2011, and its later reports don't show them separately. Lost sales, discounts and settlements over injuries are missing on both sides of the comparison. Toyota also changed the way it books recalls in the year to March 2010, which took another ¥105.7 billion off its profit without any extra repairs. The difference between Toyota and Honda is a rough way to separate the recall from the market, since the two companies differ in more than that.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data. The costs of the recalls are typed over from the annual reports, so there the question returns Toyota's net income to compare them with.

**Further reading:** US House of Representatives, "[Toyota Gas Pedals: Is the Public at Risk?](https://www.govinfo.gov/content/pkg/CHRG-111hhrg58346/html/CHRG-111hhrg58346.htm){:target="_blank"}" (2010), the hearing with Akio Toyoda. US Department of Justice, "[Deferred Prosecution Agreement](https://www.justice.gov/sites/default/files/opa/legacy/2014/03/19/toyota-def-pros-agr.pdf){:target="_blank"}" (2014), for what Toyota admitted.

{% include ft-charts-script.html %}
