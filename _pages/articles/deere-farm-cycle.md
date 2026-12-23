---
title: "Deere and the Farm Cycle: Two Busts, Only One Loss"
seo_title: "Deere and the Farm Cycle, 1985 to 2016"
date: 2033-08-30 15:00:00 +0200
last_modified_at: 2033-08-30
permalink: /articles/deere-farm-cycle
excerpt: "Corn prices halved twice for American farmers, in the 1980s and again after 2012. Deere lost money in the first bust and still earned about 6% of its revenue in the second, and its shares fell by more than half only the first time."
description: "How the farm crisis of the 1980s and the crop price slump after 2013 hit Deere's revenue, profit and shares, and why it lost money only in the first bust."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "A farmer buys a new combine when crops pay well and keeps the old one running when they don't. Deere went through that twice in thirty years, with very different results."
cover:
  image: /assets/images/articles/deere-farm-cycle/cover.jpg
  alt: "A black and white photo of a combine harvester in a field of rye in Georgia in 1936, with a man on the machine and a group of farmers in hats standing beside it."
  credit: "Combining rye on the farm of R.C. Mahaffey, Union County, Georgia, Tennessee Valley Authority, 1936, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Mahaffey,_R.C.,_Combining_rye_on_farm_of_-_NARA_-_279892.jpg"
  position: "50% 55%"
  creator: "Tennessee Valley Authority"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In its 1986 financial year, which ended around 31 October, Deere & Company, the maker of the green and yellow John Deere tractors, lost $229 million. American farmers were in the worst crisis since the 1930s. They had borrowed heavily in the 1970s to buy land at ever higher prices, and when interest rates went to record highs and crop prices fell, many could not pay. In Iowa farmland lost almost two thirds of its value from 1981 to 1987.[^land] Farmers who were fighting to keep their land did not buy new tractors, and two of Deere's oldest rivals, International Harvester and Allis-Chalmers, sold their farm machinery businesses during the crisis.

Thirty years later the same thing seemed to happen again. After a boom driven by ethanol and a drought, corn prices halved between 2012 and 2016, and Deere's revenue fell by almost a third. Yet this time Deere stayed well in profit, and its shares fell far less. What made the second bust so much milder than the first? As far as I can tell, it was mostly the state the farmers were in when prices turned. The figures are Deere's accounts for fiscal 1985 to 2025, its share price from 1980 and the World Bank's prices of corn and soybeans.

## Corn Prices Halved, Twice

What a farm earns depends mostly on the price of its crops, and in the American Midwest those are corn and soybeans. In the late 1970s those prices were high, and farmers expanded with borrowed money. Then the Federal Reserve raised interest rates to break inflation, in what became known as [the Volcker shock](/articles/volcker-shock-1979). The dollar also rose so much that American grain became expensive abroad. Exports fell, and crop prices fell with them:

{% capture code_crops %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1975-01-01", end_date="2025-12-31")

# monthly prices in US dollars a metric ton, in dollars of December 2025
crops = economics.get_commodity_prices(commodity=["Maize", "Soybeans"], deflate_with="United States")
```
{% endcapture %}
{% include ft-chart.html id="jdf-crops" src="/assets/data/article-charts.json" label="Real prices of corn and soybeans, 1975 to 2016 and 1975 to 2025" code=code_crops mcp="What were the World Bank's monthly prices of maize and soybeans from January 1975 to December 2025, deflated with US consumer prices?" %}

**After inflation, corn cost less than half as much in 1987 as in 1981.** The second boom had two sources. Laws of 2005 and 2007 required American fuel to contain more and more ethanol, most of it made from corn, while China bought ever more soybeans to feed its pigs. Then the drought of 2012 burnt the Midwest's harvest, and the season's average corn price reached $7.10 a bushel, the highest on record.[^ers] By 2016 corn prices, after inflation, had halved again.

So for corn the two busts were about equally deep. The farmers were not in the same position, though, and that showed in Deere's results.

## Farmers Stopped Buying Big Machines

A large tractor or combine costs as much as a house, and a farmer can usually run the old one for a few more seasons. That makes a company like Deere a magnified version of the farm economy: when farm incomes fall, its sales fall faster. Deere's revenue fell in both busts:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()
segments = toolkit.get_revenue_product_segmentation()

revenue = income.loc["Revenue", "1985":"2025"]

# the data provider files the agriculture and turf segment of 2012 to 2016 under this label
agriculture = segments.loc["Small Ag & Turf (SAT)", "2012":"2016"]
construction = segments.loc["Construction & Forestry (CF)", "2012":"2016"]
```
{% endcapture %}
{% include ft-chart.html id="jdf-revenue" src="/assets/data/article-charts.json" label="Revenue of Deere & Company, fiscal 1985 to 2016 and 1985 to 2025, and sales by equipment segment, 2012 to 2016" code=code_revenue mcp="What was the yearly revenue of Deere (DE) from fiscal 1985 to 2025, and the revenue of its agriculture and turf and its construction and forestry segments from 2012 to 2016?" %}

**From fiscal 2013 to 2016 Deere's sales of farm and lawn equipment fell by more than a third.** Its construction and forestry machines, which follow building rather than crops, fell by about a sixth. Net farm income in the United States, what all farms together earn after their costs, fell by close to half between its record in 2013 and 2016.[^crs] Deere saw this coming early: in August 2014 it cut its production of farm machines and laid off more than 600 workers at four factories.[^fortune] Two years later its annual report still warned that low crop prices "directly affect farm incomes, which could negatively affect sales of agricultural equipment."[^tenk16]

In the 1980s the fall in revenue was smaller in percentage terms, about an eighth from fiscal 1985 to 1986. But my figures only start in 1985, in the middle of the crisis, so they miss the start of the fall.

## A Loss in 1986, a Profit in 2016

For the company itself, the question is whether it still makes money when the orders dry up. Net margin, the share of every dollar of revenue that is left as profit for the shareholders, answers that:

{% capture code_net %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1985-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()

net_income = income.loc["Net Income", "1985":"2025"]
net_margin = net_income / income.loc["Revenue", "1985":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="jdf-net" src="/assets/data/article-charts.json" label="Net margin and net income of Deere & Company, fiscal 1985 to 2016, and net margin 1985 to 2025" code=code_net mcp="What were the net income and the net profit margin of Deere (DE) in each fiscal year from 1985 to 2025?" %}

**In fiscal 1986 Deere lost about 6.5 cents on every dollar of revenue; in fiscal 2016 it kept about 6 cents as profit.** Net income still fell by more than half from 2013 to 2016, because the costs of factories, engineers and dealers stayed while sales fell. Even so, Deere never came close to a loss.

The data shows the difference but can't say why. My reading is that the second bust came after the best years American farms had ever had. Farmers went into it with cash and land that was worth more than before, and with interest rates close to zero, so they could wait and borrow. In the 1980s they went into it with debt at high interest rates, and the land that secured that debt was losing value, so many could not buy anything at all. Next to that, Deere was a bigger and broader company by 2016, with a construction business and its own bank, John Deere Financial, which lends to farmers and dealers.

The cycle did not end there. Crop prices rose again in 2021, and once more in 2022 after Russia invaded Ukraine, and Deere had its best year ever in fiscal 2023, with revenue of about $60 billion. By fiscal 2025 revenue was down a quarter, to about $45 billion, and net income had halved to about $5 billion. That is still about 11 cents on every dollar of revenue, more than at the top of the boom of 2013.

## The Shares Fell by More Than Half Only the First Time

Investors read the two busts the same way the accounts did. In the 1980s Deere's shares lost more than half their value, while the S&P 500 went up:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["DE"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1980-01-01", end_date="2025-12-31", benchmark_ticker="^GSPC")

close = toolkit.get_historical_data()["Close"]

# Deere and the S&P 500 = 100 at the close of 2 January 1980
rebased = close / close.loc["1980-01-02"] * 100
to_2016 = rebased.loc[:"2016-12-30"]
```
{% endcapture %}
{% include ft-chart.html id="jdf-price" src="/assets/data/article-charts.json" label="Share price of Deere against the S&P 500, 2 January 1980 set to 100, 1980 to 2016 and 1980 to 2025" code=code_price mcp="What were the daily closing prices of Deere (DE) and the S&P 500 (^GSPC) from 2 January 1980 to 31 December 2025, rebased to 100 on 2 January 1980?" %}

**From its high of December 1980 to its low of August 1986, Deere's share price fell by 56%.** Over the same years the S&P 500 rose by about 70%. In the second bust the shares dipped too, and at the start of 2016 they stood more than a quarter below their high of 2011. Still, over the three years from the end of 2013 they rose by about an eighth. Investors seem to have treated the slump as a pause in buying that the company could sit out.

At the end of December 2025 a Deere share cost about $466, roughly four and a half times its price at the end of 2016. The S&P 500 roughly tripled over the same years. Neither figure includes dividends.

## Then and Now: CNH Industrial After 2023

The same cycle hit Deere's largest rival in the West seven years later. CNH Industrial, the maker of Case IH and New Holland tractors and the company that inherited International Harvester's farm business, had a strong run after crop prices rose in 2021 and 2022. Then prices fell back, farmers held on to their machines, and CNH wrote in its annual report for 2025 that "the agricultural equipment industry is currently experiencing a cyclical downturn," most of all for large farm machines in the Americas.[^cnh] Its profit fell much faster than its sales:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["CNH"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2025-12-31")

income = toolkit.get_income_statement()
revenue = income.loc["Revenue", "2022":"2025"]
net_income = income.loc["Net Income", "2022":"2025"]

close = toolkit.get_historical_data()["Close"].loc["2022-01-03":"2025-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="jdf-then-now" src="/assets/data/article-charts.json" label="Revenue and net income of CNH Industrial, 2022 to 2025, and its share price, 2022 to 2025" code=code_then_now mcp="What were the yearly revenue and net income of CNH Industrial (CNH) from 2022 to 2025, and its daily closing prices from 3 January 2022 to 31 December 2025?" %}

**From 2023 to 2025 CNH's revenue fell by about a quarter and its net income by more than three quarters.** Its shares closed 2025 at about half their high of February 2023. As at Deere, the costs stayed when the orders went, but CNH started from a much thinner margin than Deere had in 2023, earning less on each dollar of sales, so less of its profit was left.

Both companies sell machines that farmers buy only when they expect several good years in a row. For a business like this I would watch crop prices, the farm income forecasts of the US Department of Agriculture, the value of farmland and the interest rate a farmer pays to borrow. The first two say when the orders will slow. The last two say how deep the slowdown can go.

[^land]: [Purdue University, Center for Commercial Agriculture, "Trends in Land Prices, Cash Rents and Price-to-Rent Ratios for Iowa, Illinois and Indiana"](https://ag.purdue.edu/commercialag/home/paer-article/trends-in-land-prices-cash-rents-and-price-to-rent-ratios-for-iowa-illinois-and-indiana){:target="_blank"}
[^ers]: [USDA Economic Research Service, Chart of Note, 14 March 2013: record 2012/13 corn price](https://ers.usda.gov/data-products/charts-of-note/76556){:target="_blank"}
[^crs]: [Congressional Research Service, "U.S. Farm Income Outlook for 2016" (R40152), 29 December 2016](https://www.everycrsreport.com/files/20161229_R40152_c7d6532454372a310c072711089f270eeeec0137.html){:target="_blank"}
[^fortune]: [Fortune, "Deere to lay off more than 600 workers", 15 August 2014](https://fortune.com/2014/08/15/deere-layoffs-factory/){:target="_blank"}
[^tenk16]: [Deere & Company, Form 10-K for the fiscal year ended 30 October 2016](https://www.sec.gov/Archives/edgar/data/315189/000104746916017244/a2230400z10-k.htm){:target="_blank"}
[^cnh]: [CNH Industrial, Form 10-K for the year ended 31 December 2025](https://www.sec.gov/Archives/edgar/data/1567094/000156709426000006/cnhi-20251231.htm){:target="_blank"}

### Data and method

**Source:** Deere & Company's (DE) yearly income statements for fiscal 1985 to 2025 and the revenue of its equipment segments for 2012 to 2016; CNH Industrial's (CNH) income statements for 2022 to 2025; daily closing prices of Deere and the S&P 500 (^GSPC) from 2 January 1980 to 31 December 2025 and of CNH from 3 January 2022 to 31 December 2025; all from FinancialModelingPrep. Monthly prices of maize (corn) and soybeans for 1975 to 2025 come from the World Bank's Commodity Price Data (The Pink Sheet). The events follow the sources above and Deere's annual reports.

**How the series is built:** Deere's fiscal year ends around 31 October, so fiscal 2016 runs from November 2015 to October 2016. Revenue includes the financing arm, as the data provider records it. Before fiscal 1990 the provider's figures are built differently: the gross margin jumps from about 22% to 33% in 1990. The loss of fiscal 1993 ($921 million) comes from a one-off charge of about $1.1 billion for retiree health care when US accounting rules changed; before it Deere made a profit. CNH's figures are calendar years after the spin-off of Iveco Group at the start of 2022, and its share price starts after the spin-off. Share prices are adjusted for splits and leave out dividends; the S&P 500 is a price index.

**What I did to it:** crop prices are deflated with the US consumer price index into dollars of December 2025. The real yearly average price of corn was $468 a metric ton in 1981, $216 in 1987, $421 in 2012 and $215 in 2016. Net margin is net income over revenue: -6.5% in fiscal 1986, 9.5% in 2013, 5.9% in 2016 and 11.3% in 2025. Sales of agriculture and turf were $29.1 billion in fiscal 2013 and $18.5 billion in 2016; construction and forestry $5.9 billion and $4.9 billion. With 2 January 1980 as 100, Deere's highest close was 128.2 on 3 December 1980 and its lowest after it 56.0 on 4 August 1986; its high of 2011 was 1,541.6 on 4 April 2011 and its low of the second bust 1,115.0 on 25 January 2016. CNH's highest close after the spin-off was $17.90 on 1 February 2023, and it closed 2025 at $9.22. The long price charts show the last close of each week.

**Limits:** the statements start in fiscal 1985, in the middle of the farm crisis, so the fall into it shows only in the crop prices and the share price. Revenue is in dollars of each year, so levels decades apart are not comparable. Why the second bust was milder is my reading of the circumstances, not something the data measures.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([docs](/projects/financetoolkit/docs)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** the FDIC's [History of the Eighties: Lessons for the Future](https://www.fdic.gov/publications/history-eighties-lessons-future-volume-1){:target="_blank"}, whose chapter on agricultural banks describes how the farm crisis ran through rural lending; and the USDA's [Amber Waves article on farm sector and farm household income](https://www.ers.usda.gov/amber-waves/2017/august/examining-farm-sector-and-farm-household-income){:target="_blank"} (2017), on the fall in farm incomes after 2013.

{% include ft-charts-script.html %}
