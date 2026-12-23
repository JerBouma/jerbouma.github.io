---
title: "Heineken's Global Growth: Sales Doubled, the Margin Did Not"
seo_title: "Heineken's Acquisitions: Revenue, Margin, Debt and Shares"
date: 2032-06-22 15:00:00 +0200
last_modified_at: 2033-02-15
permalink: /articles/heineken-global-growth
excerpt: "From 2008 Heineken bought brewers in Britain, Mexico, Asia and Africa. Its revenue more than doubled to €28.8 billion in 2025, while its operating margin ended about where it started, near 12%."
description: "Heineken's purchases of Scottish & Newcastle, FEMSA's beer business and Tiger beer: revenue, operating margin, net debt and the share price against the AEX, 2004 to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "An Amsterdam brewer controlled by one family spent two decades buying breweries on four continents. It became far larger. Whether it became a better business is a different question."
cover:
  image: /assets/images/articles/heineken-global-growth/cover.jpg
  alt: "The machine room of the Heineken brewery in Amsterdam in 1919: two large steam engines with polished cylinders and gauges, and a large flywheel with a broad band of drive ropes."
  credit: "Machine room of the Heineken brewery in Amsterdam, 1919, unknown photographer, public domain (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Machinekamer_van_de_Heineken_bier_brouwerij_in_Amsterdam,_Nederland,1919,_SFA022805755.jpg"
  position: "50% 45%"
  creator: "Unknown author"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 25 January 2008 the board of Scottish & Newcastle, the brewer of Newcastle Brown Ale and John Smith's, agreed to be bought for 800 pence a share by two of its rivals, Heineken and Carlsberg, which split the company between them. Carlsberg took Baltika, the largest brewer in Russia, and Kronenbourg in France. Heineken took the business in Britain, with Strongbow cider and the European rights to Foster's, along with breweries in Ireland, Portugal, Finland, Belgium, the United States and India.[^sn]

It was the first of a series of large purchases that turned Heineken from a mostly European brewer into one that sells beer from Mexico to Vietnam and South Africa. What did all that buying do for the company? Its sales more than doubled between 2007 and 2025. Its operating margin, the share of each euro of sales that is left as profit from running the business, ended close to where it started, at about 12%. That matters because a brewer buys its rivals partly to earn more on every bottle it sells. The figures are Heineken's accounts from 2004 to 2025 and its share price in Amsterdam from 2007 to the end of 2025.

## A Family Brewer Goes Shopping

Heineken is a listed company that one family controls. The Heineken family controls Heineken Holding, which in turn owns half of the brewing company. Freddy Heineken, who ran the brewer for decades, had made its beer known around the world, and after his death in 2002 his daughter inherited the family's stake. By then the brand was everywhere, but most of the breweries were in Europe, where people were drinking less beer each year. The growth was in Africa, Latin America and Asia, where incomes were rising and a bottle of beer was becoming an everyday purchase. Brewing there often meant owning a local brewer, and those came up for sale only now and then. Sales jumped in the years Heineken bought one:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HEIA.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income_statement = toolkit.get_income_statement()

# revenue (after excise duties) in billions of euros, 2004 to 2025
revenue = income_statement.loc["Revenue"].astype(float) / 1e9
revenue = revenue.loc["2004":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="hgg-revenue" src="/assets/data/article-charts.json" label="Revenue of Heineken in billions of euros, 2004 to 2025" code=code_revenue mcp="What was the yearly revenue of Heineken (HEIA.AS) from 2004 to 2025, in euros, from FinancialModelingPrep?" %}

**Heineken's revenue went from about €12.6 billion in 2007 to €24 billion in 2019, almost twice as much in twelve years.** Part of that came from selling more beer, and more expensive beer, in the countries where Heineken already brewed. The jumps in 2008 and 2010, though, come from the purchases, and so does part of the rise around 2012: each added a whole country, or several, to the accounts in one go. Revenue is counted here after the excise duties that Heineken collects on its beer and passes on to governments.

## Loans for Britain and Asia, Shares for Mexico

Heineken paid for Scottish & Newcastle mostly with borrowed money, and it ended 2008 with far more debt than it had ever carried. Two years later it paid for the next one in a different way. On 11 January 2010 it agreed to buy the beer business of FEMSA, the Mexican group behind Tecate, Dos Equis and Sol, entirely in its own shares. FEMSA received a fifth of the Heineken group, and the number of Heineken shares rose by about the same amount.[^femsa] Paying in shares kept the debt down, and because the family held its majority through Heineken Holding, it kept control.

The third purchase was a contest. In the summer of 2012 Heineken, which already owned part of Asia Pacific Breweries, the Singapore brewer of Tiger beer, bid for the rest against Thai Beverage, a Thai brewer and distiller. It won with a raised offer of 53 Singapore dollars a share in August.[^apb] This one was paid for in cash again:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HEIA.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance_sheet = toolkit.get_balance_sheet_statement()

# net debt (borrowing minus cash) in billions of euros, 2004 to 2025
net_debt = balance_sheet.loc["Net Debt"].astype(float) / 1e9
net_debt = net_debt.loc["2004":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="hgg-debt" src="/assets/data/article-charts.json" label="Net debt of Heineken in billions of euros, 2004 to 2025" code=code_debt mcp="What was the net debt of Heineken (HEIA.AS) at the end of each year from 2004 to 2025, in euros, from FinancialModelingPrep?" %}

**Net debt, what Heineken had borrowed minus the cash it held, went from about €2 billion at the end of 2007 to €12 billion at the end of 2012.** It never went back to where it had been before 2008. Heineken kept buying smaller brewers, and in April 2023 it completed the purchase of Distell, the South African maker of Savanna cider, together with Namibia Breweries.[^distell] At the end of 2025 net debt was about €16 billion. That is a lot of money, but Heineken never borrowed on the scale of AB InBev, which [bought SABMiller with borrowed money](/articles/ab-inbev-sabmiller-debt) and ended up with net debt of more than $110 billion.

## The Margin Came Back to Where It Started

The question for any company that grows by buying is whether the larger business earns more on each euro of sales than the smaller one did. Brewers expect it to, because one company can buy barley, cans and advertising for many countries at once, and spread the cost of its head office over far more beer. For Heineken that showed up slowly:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HEIA.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2003-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income_statement = toolkit.get_income_statement()

# operating profit as a share of revenue, 2004 to 2025
operating_margin = income_statement.loc["Operating Income"].astype(float) / income_statement.loc["Revenue"].astype(float)
operating_margin = operating_margin.loc["2004":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="hgg-margin" src="/assets/data/article-charts.json" label="Operating margin of Heineken, 2004 to 2025" code=code_margin mcp="What was the operating profit margin of Heineken (HEIA.AS) for each year from 2004 to 2025, from FinancialModelingPrep?" %}

**The operating margin rose from 12% in 2007 to about 15% in 2019, and in 2025 it was 11.8%.** The spike in 2012 is a one-off: when Heineken bought the rest of Asia Pacific Breweries, the stake it already held was valued at the price it paid, and that gain was booked as profit. From 2013 to 2019 the margin crept up.

Then the pandemic closed bars and restaurants. In 2020 sales fell by about a sixth, Heineken wrote down several of the businesses it had bought and made a net loss of about €200 million.[^loss2020] Sales and the margin both recovered quickly, and when the cost of energy, barley and glass went up in 2022, Heineken raised its prices. The higher margin did not last. In 2025 the margin was back at about its level of 2007, on more than twice the sales. My reading is that the higher prices did no more than cover the higher costs, and that more of the sales now came from countries where beer earns a lower margin. The data shows the outcome, not which of the two weighed more.

## Investors Paid for Growth, Then Took Some Back

For more than a decade the shares did better than the margin. Investors paid more and more for each euro of Heineken's profit, because a brewer with a well-known brand and a growing share of its sales in emerging markets looked like a safe way to invest in growth:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["HEIA.AS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2007-01-01", end_date="2025-12-31", benchmark_ticker="^AEX", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["HEIA.AS", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 31 December 2007, before the Scottish & Newcastle deal was agreed
rebased = close.loc["2007-12-31":]
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="hgg-price" src="/assets/data/article-charts.json" label="Share price of Heineken against the AEX, 31 December 2007 = 100, 2007 to 2025" code=code_price mcp="What were the daily closing prices of Heineken (HEIA.AS) and the AEX (^AEX) from 31 December 2007 to 31 December 2025?" %}

**By the end of 2019 Heineken's shares were worth a little more than twice what they had been at the end of 2007, while the AEX had risen by less than a fifth.** They reached a record of about €105 in May 2023. After that, beer sales in Europe and Asia stalled, and in July 2024 Heineken wrote down its stake in China Resources Beer, its partner in China, by about €870 million.[^crb] On 31 December 2025 the shares closed at about €70, a third below the record, and Heineken was worth about €39 billion on the stock market. Over the eighteen years from the end of 2007, the shares had by then risen less than the AEX.

Part of the earlier rise came from the market paying a higher price for the same profit, and that part can go as quickly as it came. The chart leaves out dividends, which Heineken paid every year, so a shareholder did better than it shows. The same goes for someone who invested in the AEX.

## Then and Now: Asahi Bought Europe and Australia

Asahi, the Japanese brewer of Super Dry, also went shopping a few years later. When AB InBev had to sell businesses to get its purchase of SABMiller approved, Asahi bought Peroni and Grolsch in 2016 and the brewers of Pilsner Urquell and Tyskie in Central and Eastern Europe in 2017. In June 2020 it added Carlton & United Breweries, the largest brewer in Australia, also from AB InBev.[^cub] Asahi paid for most of this with loans:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["2502.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2012-01-01", end_date="2024-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income_statement = toolkit.get_income_statement()
balance_sheet = toolkit.get_balance_sheet_statement()

# revenue and net debt in trillions of yen, 2015 to 2024
revenue = income_statement.loc["Revenue"].astype(float) / 1e12
net_debt = balance_sheet.loc["Net Debt"].astype(float) / 1e12
asahi = {"Revenue": revenue.loc["2015":"2024"], "Net debt": net_debt.loc["2015":"2024"]}
```
{% endcapture %}
{% include ft-chart.html id="hgg-then-now" src="/assets/data/article-charts.json" label="Revenue and net debt of Asahi Group in trillions of yen, 2015 to 2024" code=code_then_now mcp="What were the revenue and the net debt of Asahi Group (2502.T) for each year from 2015 to 2024, in yen, from FinancialModelingPrep?" %}

**Asahi's revenue rose by about three quarters between 2015 and 2024, to ¥2.9 trillion, while its net debt more than tripled, to ¥1.3 trillion.** Its operating margin went from about 8% to just under 10% over the same years. That is a step up, but a small one next to the change in size.

Both brewers bought the growth they could not get from beer drinkers at home, and both ended up with far larger sales and more debt. For a company that grows by buying, I would watch the operating margin of the whole group a few years after each deal. Next to that, I would compare the debt with what the business earns, and check how much of the share price rests on investors paying more for the same profit.

[^sn]: [Drinks International, "Carlsberg and Heineken get their S&N prize", 2008](https://drinksint.com/news/archivestory.php/aid/258/.html){:target="_blank"}
[^femsa]: [FoodIngredientsFirst, "Heineken to Acquire FEMSA Beer Business in $7.6 Billion Deal", 11 January 2010](https://www.foodingredientsfirst.com/news/heineken-to-acquire-femsa-beer-business-in-76-billion-deal.html){:target="_blank"}
[^apb]: [Fox Business (Reuters), "Heineken Raises Bid to $53 a Share for Tiger Brewer", 17 August 2012](https://www.foxbusiness.com/markets/heineken-raises-bid-to-53-a-share-for-tiger-brewer){:target="_blank"}
[^distell]: [Yumda, "Heineken successfully completes acquisition of Distell and Namibia Breweries", April 2023](https://www.yumda.com/en/news/1180299/heineken-successfully-completes-acquisition-of-distell-and-namibia-breweries-to-create-heineken-beverages.html){:target="_blank"}
[^loss2020]: [Brauwelt, "Heineken slips to a loss in 2020", February 2021](https://brauwelt.com/en/international-report/europe-russia/642658-heineken-slips-to-a-loss-in-2020){:target="_blank"}
[^crb]: [Brauwelt, "Heineken writes down China business by nearly USD 1 billion", July 2024](https://brauwelt.com/en/international-report/europe-russia/647164-heineken-writes-down-china-business-by-nearly-usd-1-billion){:target="_blank"}
[^cub]: [BeverageDaily, "AB InBev completes sale of Carlton & United Breweries to Asahi", 1 June 2020](https://www.beveragedaily.com/Article/2020/06/01/AB-InBev-completes-sale-of-Carlton-United-Breweries-to-Asahi){:target="_blank"}

### Data and method

**Source:** Heineken N.V.'s (HEIA.AS) yearly accounts for 2004 to 2025 and its daily closing prices in Amsterdam from 31 December 2007 to 31 December 2025, with the AEX (^AEX), are from FinancialModelingPrep, as are Asahi Group's (2502.T) yearly accounts for 2015 to 2024. The purchases, the write-downs and the 2020 loss follow the sources above.

**How the series is built:** Heineken reports in euros and its financial year is the calendar year. Revenue is after excise duties. The accounts start in 2004, the first year Heineken restated on IFRS; FinancialModelingPrep's prices for Heineken start in June 2007. Net debt is total debt minus cash. Operating profit is as reported, with one-off gains and costs included. Asahi's financial year is the calendar year too. Prices are without dividends and as adjusted by FinancialModelingPrep for changes in the number of shares.

**What I did to it:** the operating margin is operating profit divided by revenue. Revenue was €12.56 billion in 2007, €23.97 billion in 2019, €19.72 billion in 2020 and €28.75 billion in 2025; the operating margin was 12.0% in 2007, 20.1% in 2012, 15.4% in 2019, 10.2% in 2020 and 11.8% in 2025, and averaged 12.8% from 2004 to 2007 and 12.7% from 2021 to 2025. Net debt was €1.96 billion at the end of 2007, €9.36 billion at the end of 2008, €12.43 billion at the end of 2012 and €15.68 billion at the end of 2025. The weighted number of shares rose from 489 million in 2009 to 585 million in 2011 with the FEMSA deal. The shares closed at €44.22 on 31 December 2007, stood at 214.7 against 117.2 for the AEX at the end of 2019 (31 December 2007 = 100), reached their record close of €105.40 on 4 May 2023 (238.4 against 143.7) and closed at €69.74 on 31 December 2025 (157.7 against 184.4), 33.8% below the record; the market value is that price times the weighted number of shares in 2025. Asahi's revenue was ¥1.69 trillion in 2015 and ¥2.94 trillion in 2024, its net debt ¥0.41 trillion in 2015, ¥1.88 trillion in 2020 and ¥1.31 trillion in 2024, and its operating margin 8.3% in 2015 and 9.7% in 2024. The price chart shows the last close of each week.

**Limits:** the accounts are those FinancialModelingPrep reports, and Heineken's own measure of operating profit before one-off items gives a higher and steadier margin than the reported figure used here. Revenue in euros moves with the currencies Heineken sells in, from the Mexican peso to the Nigerian naira, so part of every change is the exchange rate. The accounts don't split growth into beer that was bought and beer that was sold by the businesses Heineken already owned, so the charts show the timing of the purchases, not their exact effect.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Heineken's [annual reports](https://www.theheinekencompany.com/investors/results-reports-webcasts-presentations){:target="_blank"}, in particular the one for 2012, with the purchase of Asia Pacific Breweries and the gain on the stake it already held, and the one for 2024, which splits revenue and operating profit by region and explains Heineken's own measure of operating profit before one-off items.

{% include ft-charts-script.html %}
