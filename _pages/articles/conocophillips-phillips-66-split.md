---
title: "ConocoPhillips Spins Off Phillips 66: The Refiner Did Better"
seo_title: "ConocoPhillips and the Phillips 66 Spin-Off, 2011 to 2016"
date: 2034-01-24 15:00:00 +0100
last_modified_at: 2034-01-24
permalink: /articles/conocophillips-phillips-66-split
excerpt: "ConocoPhillips split off its refineries as Phillips 66 in April 2012. By the end of 2016 Phillips 66's shares were worth about two and a half times their first price, while ConocoPhillips had lost about a tenth and cut its dividend by two thirds."
description: "ConocoPhillips spun off Phillips 66 in 2012. By 2016 the refiner's shares were up about 2.5 times, while ConocoPhillips, hit by the oil crash, had lost a tenth."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "For a decade ConocoPhillips pumped oil, refined it and sold it at its own petrol stations. Then it split in two, and its owners found out how differently the two halves moved with the price of oil."
cover:
  image: /assets/images/articles/conocophillips-phillips-66-split/cover.jpg
  alt: "An aerial photograph of an oil refinery with tall columns and white storage tanks, surrounded by green fields and woods, with the blue water of the Gulf of Mexico and ships on the horizon."
  credit: "An oil refinery on the Gulf of Mexico near Houston, Texas, by Carol M. Highsmith, public domain (Library of Congress, via Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:An_oil_refinery_on_the_Gulf_of_Mexico_near_Houston,_Texas_LCCN2011635061.tif"
  position: "50% 55%"
  creator: "Carol M. Highsmith"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 14 July 2011 the board of ConocoPhillips said it would split the company in two.[^plan] One half would keep the oil and gas fields. The other half, with the refineries and the petrol stations, would be handed to shareholders as a company of its own. Jim Mulva, who had run the group since Conoco and Phillips Petroleum merged in 2002, would retire once it was done.

Was the split a good idea for the owners? In the first years it mostly worked out for the refiner. Phillips 66, as the new company was called, did far better on the stock market than ConocoPhillips, and when the oil price collapsed in 2014 the half with the oil fields took most of the blow. That makes it a clear case of what happens when an integrated oil company becomes two companies, each with its own exposure to the oil price. The figures are the yearly accounts of both companies from 2011 and their share prices against the S&P 500 from the last day before the separation.

## Refining Brought Most of the Revenue, Less Than Half the Profit

An integrated oil company owns the whole chain, from the well to the pump. The idea is that the parts balance each other: when crude is expensive the oil fields earn more, and when it is cheap the refineries pay less for it. By 2011 investors did not seem to value that balance very much. Marathon Oil had split off its refineries as Marathon Petroleum only two weeks before, on 30 June 2011, in the same way: one share of the new company for every two shares of the old.[^mro]

In Mulva's words, two companies "focused on their respective industries will be better positioned to pursue their individually focused business strategies".[^plan] ConocoPhillips' shares rose by about 1.6% on the day of the announcement, while the S&P 500 fell. The accounts both companies later published show how unequal the two halves were:

{% capture code_margins %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["COP", "PSX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

revenue = income.xs("Revenue", level=1)
net_income = income.xs("Net Income", level=1)

# ConocoPhillips: profit from continuing operations, the business it kept
net_income.loc["COP"] = income.loc[("COP", "Net Income from Continuing Operations")]

net_margin = net_income / revenue
```
{% endcapture %}
{% include ft-chart.html id="cop-margins" src="/assets/data/article-charts.json" label="Net margin of ConocoPhillips and Phillips 66, 2011 to 2016 and 2011 to 2025" code=code_margins mcp="What were the yearly revenue of ConocoPhillips (COP) and Phillips 66 (PSX) from 2011 to 2025, the net income from continuing operations of ConocoPhillips and the net income of Phillips 66, from the income statements of FinancialModelingPrep?" %}

**In 2011 the refining half brought in three quarters of the revenue but only about two fifths of the profit.** A refiner buys crude, turns it into petrol, diesel and jet fuel and sells those on, and keeps only the gap between the two prices. From 2011 to 2014 Phillips 66 kept about 2.6 cents of every dollar it sold as profit, ConocoPhillips about 12.5 cents. Inside one group, the refineries made the company look far larger than its profits did.

This was essentially the argument for a split. Someone who bought ConocoPhillips' shares also bought a refiner, whether they wanted one or not, and after the split they could choose.

## Phillips 66 Pulled Ahead While Oil Was Still Expensive

The separation was done after the market closed on 30 April 2012. Phillips 66 took the refineries, the petrol stations, the pipelines and half of the chemicals maker Chevron Phillips Chemical. Every ConocoPhillips shareholder received one Phillips 66 share for every two ConocoPhillips shares, and the next day Phillips 66 began trading on the New York Stock Exchange.[^psx] For the first two years the oil price hardly moved, with Brent at about $110 a barrel. The two shares still went very different ways:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["COP", "PSX"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-04-30", end_date="2025-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["COP", "PSX", "Benchmark"]].dropna()

# two ConocoPhillips shares kept, with the Phillips 66 share they received
close["Holding"] = close["COP"] + 0.5 * close["PSX"]

# all = 100 at the close of 30 April 2012, the last day before the separation
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="cop-price" src="/assets/data/article-charts.json" label="Share prices of ConocoPhillips and Phillips 66 against the S&P 500, 30 April 2012 = 100, to 2016 and to 2025" code=code_price mcp="What were the daily closing prices of ConocoPhillips (COP), Phillips 66 (PSX) and the S&P 500 (^GSPC) from 30 April 2012 to 31 December 2025, from Yahoo Finance, rebased to 100 on 30 April 2012?" %}

**By the end of 2013 Phillips 66's shares were worth more than twice their price on the day of the split, while ConocoPhillips had risen by about as much as the S&P 500.** Much of that had to do with where the refineries were. In 2012 oil production in North Dakota and Texas grew faster than the pipelines could carry it to the refining centres, and inland American crude cost about $19 a barrel less than Brent on average.[^eia] A refiner in the middle of the country could buy that cheap crude and sell its petrol at prices set by the world market. By the summer of 2013 the gap had almost closed, so it explains the first year better than the second. That is my reading; the data shows the timing, not the cause.

An owner who simply kept both shares did better than the S&P 500 until the end of 2014. Over the longer run that changed. On 31 December 2025 Phillips 66's shares were worth almost four times their first price, ConocoPhillips' about 1.7 times and the S&P 500 almost five times. Two ConocoPhillips shares together with the Phillips 66 share they had brought were worth a bit more than twice what they had been. On price alone that is about a third of what the index gained, although both oil companies paid out much of their profit as dividends, which this comparison leaves out.

## The Oil Crash Hit the Producer Hardest

In June 2014 Brent was still at about $112 a barrel. American shale oil kept growing, Saudi Arabia chose not to cut its own output, and by January 2016 Brent cost about $31. For a refiner a lower oil price lowers both what it pays and what it charges. A producer only sells, and ConocoPhillips' accounts showed it within a year:

{% capture code_income %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["COP"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement()

revenue = income.loc["Revenue"]
net_income = income.loc["Net Income from Continuing Operations"]
```
{% endcapture %}
{% include ft-chart.html id="cop-income" src="/assets/data/article-charts.json" label="Revenue and net income of ConocoPhillips, 2012 to 2016 and 2012 to 2025" code=code_income mcp="What were the yearly revenue and net income from continuing operations of ConocoPhillips (COP) from 2012 to 2025, from the income statements of FinancialModelingPrep?" %}

**ConocoPhillips' revenue fell by more than half between 2014 and 2016, and it lost money in both 2015 and 2016.** From its high in July 2014 to its low in February 2016 its share price fell by almost two thirds. Over the same months Phillips 66's shares fell by about a tenth. The refiner felt the fall too, in its profit, which dropped from about $4.2 billion in 2015 to $1.6 billion in 2016. Inside the old group the refineries would have softened the producer's fall, but they now belonged to a separate company.

On 4 February 2016 ConocoPhillips cut its quarterly dividend to 25 cents a share from 74 cents. Ryan Lance, who had led the company since the split, also cut the year's investment budget.[^div] For many owners the dividend was the main reason to hold a large oil producer, and in 2011 the company had said it would keep raising what it paid out to shareholders.[^plan] At the end of 2016 the shares were still about a tenth below their level on the day of the separation, while the S&P 500 was up by more than half.

The company recovered with the oil price, and it grew by buying other producers. In 2025 ConocoPhillips earned about $8 billion on revenue of about $59 billion. Phillips 66 earned about $4.4 billion on revenue of about $132 billion, so the refiner still had more than twice the revenue and a little over half the profit.

## Then and Now: Murphy Oil and Murphy USA

Murphy Oil made the same choice the year after. On 30 August 2013 it spun off Murphy USA, its chain of petrol stations, as a separate company and handed its shares to Murphy Oil's owners.[^mur] Murphy Oil kept its oil and gas fields from the Gulf of Mexico to Malaysia. The oil price then did to Murphy what it did to ConocoPhillips, only more so:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["MUR", "MUSA"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2013-08-29", end_date="2019-12-31", benchmark_ticker="^GSPC", convert_currency=False, enforce_source="YahooFinance")

close = toolkit.get_historical_data()["Close"][["MUR", "MUSA", "Benchmark"]].dropna()

# all = 100 at the close of 29 August 2013, the last day before the spin-off
rebased = close / close.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="cop-then-now" src="/assets/data/article-charts.json" label="Share prices of Murphy Oil and Murphy USA against the S&P 500, 29 August 2013 = 100, to 31 December 2019" code=code_then_now mcp="What were the weekly closing prices of Murphy Oil (MUR), Murphy USA (MUSA) and the S&P 500 (^GSPC) from 29 August 2013 to 31 December 2019, from Yahoo Finance, rebased to 100 on 29 August 2013?" %}

**By February 2016 Murphy Oil's shares had lost almost three quarters of their value since the spin-off, while Murphy USA's were up by about three fifths.** A chain of petrol stations earns a margin on every gallon it sells, which depends far less on what crude costs, and Murphy USA's profit stayed at about $200 million a year while Murphy Oil lost about $2.3 billion in 2015. At the end of 2019 its shares were still worth less than half of what they had been before the spin-off, while Murphy USA's had more than tripled and the S&P 500 had almost doubled.

In both cases the owners got what the split promised, a company that moved with the oil price and one that moved far less with it, and within about two years of the split the oil price fell by more than half. For a spin-off like this I would look at the profit of the two halves before the split, from the segment figures in the old company's annual report, and at how each moved with the oil price, because those show which half has been carrying the other.

[^plan]: [ConocoPhillips, "ConocoPhillips Pursuing Plan to Separate Into Two Stand-Alone, Publicly Traded Companies", press release of 14 July 2011, Form 8-K exhibit 99.1 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0001163165/000095012311065569/h83473exv99w1.htm){:target="_blank"}
[^mro]: [Marathon Oil, Form 8-K on the completion of the spin-off of Marathon Petroleum, July 2011 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000101778/000010177811000034/form8k2011july1.htm){:target="_blank"}
[^psx]: [Phillips 66, annual report on Form 10-K for 2012 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0001534701/000153470113000006/psx_20121231-10k.htm){:target="_blank"}
[^eia]: [US Energy Information Administration, "Spread narrows between Brent and WTI crude oil benchmark prices", Today in Energy, 5 August 2013](https://www.eia.gov/todayinenergy/detail.php?id=12391){:target="_blank"}
[^div]: [ConocoPhillips, fourth-quarter and full-year 2015 results and lower quarterly dividend, 4 February 2016, Form 8-K exhibit 99.1 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0001163165/000115752316004452/a51272906ex99_1.htm){:target="_blank"}
[^mur]: [Murphy Oil, annual report on Form 10-K for 2013 (SEC filing)](https://www.sec.gov/Archives/edgar/data/0000717423/000119312514077534/d642704d10k.htm){:target="_blank"}

### Data and method

**Source:** yearly income statements of ConocoPhillips (COP) and Phillips 66 (PSX) from 2011 to 2025 and of Murphy Oil (MUR) and Murphy USA (MUSA) from 2013 to 2019, from FinancialModelingPrep; daily closing prices of ConocoPhillips, Phillips 66 and the S&P 500 (^GSPC) from 30 April 2012 to 31 December 2025, and of Murphy Oil, Murphy USA and the S&P 500 from 29 August 2013 to 31 December 2019, from Yahoo Finance; monthly Brent prices from the World Bank's commodity price data. The dates and terms of the two separations and the dividend cut are from the companies' SEC filings.

**How the series is built:** FinancialModelingPrep shows ConocoPhillips' accounts from 2010 onwards restated without the refining business, so nothing here uses its figures from before 2011. Phillips 66's figures for 2011 come from the accounts it published for the business before it was separated. ConocoPhillips' profit is its profit from continuing operations throughout: for 2012 that leaves out Phillips 66's results up to the separation, and for 2012 to 2014 about $1 billion a year from oil and gas fields it sold, booked as discontinued operations; from 2015 it equals net income. Yahoo Finance adjusts ConocoPhillips' and Murphy Oil's prices before the separations for the shares they handed out. Prices leave out dividends.

**What I did to it:** net margin is net income over revenue. Prices are rebased to 100 at the close of 30 April 2012 and of 29 August 2013, the last trading days before each separation, when Phillips 66 and Murphy USA were already trading on a when-issued basis. The holding is two ConocoPhillips shares plus one Phillips 66 share. The longer tabs and the Murphy chart show the close of each week, the Murphy chart on a log scale. In 2011 ConocoPhillips had revenue of $64.2 billion and profit of $7.19 billion, Phillips 66 $196.7 billion and $4.78 billion: 75.4% of the revenue and 39.9% of the profit. Net margins averaged 12.5% and 2.6% from 2011 to 2014. ConocoPhillips' revenue was $52.5 billion in 2014 and $23.7 billion in 2016, its profit -$4.37 billion in 2015, -$3.56 billion in 2016 and $7.99 billion in 2025, on revenue of $58.9 billion; Phillips 66 earned $4.23 billion in 2015, $1.55 billion in 2016 and $4.40 billion in 2025, on $132.2 billion. The Brent-WTI spread averaged about $19 a barrel in 2012 and just over $3 in July 2013 (EIA). Against 30 April 2012, ConocoPhillips stood at 129.4 at the end of 2013, 158.9 at its high of 23 July 2014, 58.4 at its low of 11 February 2016, 91.8 at the end of 2016 and 171.4 on 31 December 2025; Phillips 66 at 226.5, 238.7, 214.1, 253.8 and 379.0; the S&P 500 at 132.2, 142.1, 130.8, 160.2 and 489.7; the holding at 152.5 at the end of 2013, 130.3 at the end of 2016 and 220.8 on 31 December 2025. Phillips 66 fell by 10.3% from 23 July 2014 to 11 February 2016. Brent averaged $112.0 over 2012, $111.9 in June 2014 and $30.8 in January 2016. Against 29 August 2013, Murphy Oil stood at 28.1 on 11 February 2016 and 47.2 at the end of 2019, Murphy USA at 161.6 and 319.7, the S&P 500 at 111.7 and 197.2; Murphy Oil's net income was -$2.27 billion in 2015.

**Limits:** the two companies' revenue doesn't add up to the old group's, because oil one half sold to the other is counted in both. The share prices leave out dividends, which were large for both companies. The role of cheap inland crude in Phillips 66's early lead is my reading; the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Patrick J. Cusatis, James A. Miles and J. Randall Woolridge (1993), [*Restructuring through spinoffs: The stock market evidence*](https://doi.org/10.1016/0304-405X%2893%2990009-Z){:target="_blank"}, Journal of Financial Economics 33(3), on how parents and spun-off companies performed in the years after a spin-off; and [Chevron's purchase of Texaco](/articles/chevron-buys-texaco), an oil merger whose results said more about the oil price than about the deal.

{% include ft-charts-script.html %}
