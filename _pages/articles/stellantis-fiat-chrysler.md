---
title: "Fiat's Chrysler Deal: Twice the Sales, the Same Thin Margin"
seo_title: "Fiat, Chrysler and Stellantis: From Chapter 11 to the PSA Merger"
date: 2031-06-10 15:00:00 +0200
last_modified_at: 2032-02-03
permalink: /articles/stellantis-fiat-chrysler
excerpt: "Fiat took over a bankrupt Chrysler in 2009 without paying cash and more than doubled its sales by 2012. Its operating margin stayed below 7% until the merger with Peugeot in 2021, and in 2025 Stellantis lost €22 billion."
description: "Fiat, Chrysler and Stellantis from Chrysler's 2009 bankruptcy to the 2021 merger with PSA: revenue, operating margins, debt and the share price, to 2025."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Fundamental Analysis, Company History]
share: true
series: company
standfirst: "In 2009 a mid-sized Italian carmaker took charge of a bankrupt American one, paying with engines and know-how instead of money. Twelve years and one more merger later, the two had become Stellantis."
cover:
  image: /assets/images/articles/stellantis-fiat-chrysler/cover.jpg
  alt: "A long, low grey factory hall behind a wire fence and a field of tall grass and wild flowers, with mounds of gravel in front of it and a blue summer sky above."
  credit: "The west end of the Belvidere Assembly Plant in Illinois during its closure, photo by Morlack7, July 2026, CC0 (Wikimedia Commons)"
  link: "https://commons.wikimedia.org/wiki/File:Belvidere_Assembly_Plant_South_Summer_2026_West_End.jpg"
  position: "50% 62%"
  creator: "Morlack7"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 30 April 2009 Chrysler filed for bankruptcy in New York, thirty years after Washington had first saved the smallest of Detroit's carmakers with loan guarantees. The plan that came with the filing gave a fifth of the new company to Fiat. Fiat put in no money. It brought small engines, small-car designs and a manager, Sergio Marchionne, who had pulled Fiat itself back from the edge a few years before.[^treasury]

Did taking over Chrysler make Fiat a better business, or only a bigger one? It made it bigger first: by 2012 its sales had more than doubled. The profit it made on each euro of sales barely moved, and it took a second merger, with Peugeot's owner PSA in 2021, to lift it for a few years before it fell away again. For anyone who looks at a merger between two weak companies, the story shows that scale can rescue a business without making it earn more on each sale. The figures are the yearly accounts of Fiat, Fiat Chrysler Automobiles and Stellantis from 2010 to 2025 and the share price in Milan from the day before Chrysler's filing to the end of 2025.

## A Bankrupt Rival That Doubled Fiat's Sales

Chrysler went bankrupt the same spring as General Motors, in the worst year for American car sales in decades. Its owner, the private equity firm Cerberus, had bought it from Daimler only in 2007, and the US Treasury had kept it going since the end of 2008 with emergency loans. The Obama administration's car task force would only lend more if Chrysler found a partner, and Fiat was willing to be that partner.

The bankruptcy took six weeks. On 10 June 2009 a new Chrysler bought the old one's factories and brands, owned for the most part by the healthcare trust of the United Auto Workers union, with smaller stakes for the US and Canadian governments and Fiat's 20%.[^close] Fiat could earn a larger stake by building a fuel-efficient Fiat engine in America and selling Chrysler cars abroad. In the spring of 2011 Chrysler repaid its government loans, which opened the way for Fiat to take control of the company. That summer Fiat bought out the US Treasury and owned more than half. From June 2011 Fiat counted Chrysler's sales as its own:

{% capture code_revenue %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["STLAM.MI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

income = toolkit.get_income_statement().T.astype(float)
income.index = income.index.astype(str)

# revenue of Fiat, FCA and Stellantis in billions of euros, 2010 to 2025
revenue = (income["Revenue"] / 1e9).loc["2010":"2025"]
```
{% endcapture %}
{% include ft-chart.html id="stl-revenue" src="/assets/data/article-charts.json" label="Revenue of Fiat, FCA and Stellantis in billions of euros, 2010 to 2020 and 2010 to 2025" code=code_revenue mcp="What was the revenue of Stellantis (STLAM.MI), formerly Fiat and Fiat Chrysler Automobiles, for each year from 2010 to 2025, in euros, from FinancialModelingPrep?" %}

**Fiat's revenue went from about €36 billion in 2010 to €84 billion in 2012.** Almost all of that was Chrysler. Fiat had been a European carmaker with a strong hand in Brazil, selling small cars at low prices in a European market that was shrinking after the euro crisis. Chrysler brought Jeep and the Ram pickups, the most profitable vehicles in the group, and the American market, where they sold. On 1 January 2014 Fiat agreed to buy the rest of Chrysler from the union trust for $3.65 billion.[^veba] That October the combined company, Fiat Chrysler Automobiles, listed in New York.

## Bigger, but Earning the Same on Each Car

Operating margin is what a company keeps from each euro of sales after paying for its factories, workers, parts and offices, before interest and tax. For a carmaker it is the clearest test of whether size pays.

For Fiat it did not, at least not for the first ten years:

{% capture code_margin %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["STLAM.MI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2010-01-01", end_date="2025-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

# operating income as a share of revenue, 2010 to 2025
operating_margin = toolkit.ratios.get_operating_margin()
```
{% endcapture %}
{% include ft-chart.html id="stl-margin" src="/assets/data/article-charts.json" label="Operating margin of Fiat, FCA and Stellantis, 2010 to 2020 and 2010 to 2025" code=code_margin mcp="What was the operating margin of Stellantis (STLAM.MI), formerly Fiat and Fiat Chrysler Automobiles, for each year from 2010 to 2025, from FinancialModelingPrep?" %}

**From 2010 to 2020 the margin averaged about 4.5%, and in no year did it reach 7%.** Fiat's costs had grown just as fast as its sales. Chrysler's profits in America were eaten up by losses in Europe, where Fiat had too many factories for the cars it sold, and by the cost of developing models for two sets of brands. Marchionne said as much himself. In the spring of 2015 he gave analysts a presentation called "Confessions of a Capital Junkie", which argued that carmakers spent billions developing the same parts side by side and earned less on the money they invested than that money cost them. He made no secret that he hoped for a merger with General Motors, and GM's chief executive Mary Barra turned the idea down.[^junkie]

Marchionne died in 2018, and the merger came after that. In 2019 FCA tried Renault, then agreed terms with PSA, the owner of Peugeot, Citroën and Opel, and on 16 January 2021 the two became Stellantis, with PSA's chief executive Carlos Tavares in charge.[^merger] For three years the margin was above 10%. The data shows the timing, not the cause: those were also the years of the chip shortage, when carmakers could build fewer cars than buyers wanted and all of them charged more for each one.

By 2024 that was over. Stellantis had too many unsold cars in America at prices buyers would not pay, and Tavares resigned that December. In 2025 Stellantis lost about €22 billion, its first loss as Stellantis, after writing off a large part of its plans for electric cars along with factories and other costs.[^fy2025] Without those charges it would have been close to breaking even.

## Paying Down the Debt Before the Next Deal

Chrysler came with debts of its own, and Marchionne set himself a target: by the end of his plan in 2018 the group would hold more cash than it owed. Net debt is what a company owes after subtracting the cash it holds, and from 2015 it came down year after year:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["STLAM.MI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2011-01-01", end_date="2020-12-31", convert_currency=False, enforce_source="FinancialModelingPrep")

balance = toolkit.get_balance_sheet_statement().T.astype(float)
balance.index = balance.index.astype(str)

# total debt minus cash at the end of each year in billions of euros, 2011 to 2020
net_debt = ((balance["Total Debt"] - balance["Cash and Cash Equivalents"]) / 1e9).loc["2011":"2020"]
```
{% endcapture %}
{% include ft-chart.html id="stl-debt" src="/assets/data/article-charts.json" label="Net debt of Fiat and FCA in billions of euros, 2011 to 2020" code=code_debt mcp="What were the total debt and the cash and cash equivalents of Stellantis (STLAM.MI), formerly Fiat and Fiat Chrysler Automobiles, at the end of each year from 2011 to 2020, in euros, from FinancialModelingPrep?" %}

**Net debt fell from about €11 billion at the end of 2014 to below zero at the end of 2019.** The money came from Chrysler's profits on Jeeps and pickups and from selling what did not fit. Fiat had already split off its trucks and tractors as Fiat Industrial in 2011. In 2015 FCA sold a tenth of Ferrari on the stock market and in January 2016 handed the rest to its own shareholders. Next to that, it was known for spending less on new models than its rivals, which helped the cash but left its range older than theirs. A carmaker without net debt was a more attractive partner, and the merger with PSA was completed about a year after it got there.

## Shares That Paid for the Deals

Much of what shareholders gained came from the deals themselves, including the trucks and Ferrari that Fiat handed to them as separate companies. For years the market barely noticed Chrysler, and then it did:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["STLAM.MI"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2009-04-01", end_date="2025-12-31", benchmark_ticker="FTSEMIB.MI", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["STLAM.MI", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 29 April 2009, the day before Chrysler filed for bankruptcy
rebased = close.loc["2009-04-29":].dropna()
rebased = rebased / rebased.iloc[0] * 100
to_2021 = rebased.loc[:"2021-01-15"]
```
{% endcapture %}
{% include ft-chart.html id="stl-price" src="/assets/data/article-charts.json" label="Share price of Fiat, FCA and Stellantis in Milan against the FTSE MIB, 29 April 2009 = 100, 2009 to 2021 and 2009 to 2025" code=code_price mcp="What were the closing prices of Stellantis (STLAM.MI), formerly Fiat and Fiat Chrysler Automobiles, and the FTSE MIB (FTSEMIB.MI) on 29 April 2009, 1 June 2018, 15 January 2021, 25 March 2024 and at the end of each year from 2009 to 2025, from FinancialModelingPrep?" %}

**By its last day of trading as FCA in January 2021 the share was worth more than five times as much, while the FTSE MIB index of the largest Italian companies had risen by a fifth.** Three years after the bankruptcy the shares were barely above where they had started. They took off in 2013, as Fiat moved to take all of Chrysler, and reached a high early in 2018 at more than eight times their level of 2009. On 25 July 2018 FCA announced that Marchionne had died, hours before it cut its profit forecast, and the shares fell by about a sixth that day.[^july2018]

Stellantis went higher still, to a peak in March 2024, and then lost about two thirds of its value by the end of 2025. At that point it stood at about four times its level of April 2009, below where FCA had been on its last day, so the gains of the Stellantis years were all gone.

## Then and Now: Nissan and Honda

The same idea came up in Japan at the end of 2024. Nissan's profits had collapsed, mostly in America, where it had too few hybrids to sell, and in November it had announced 9,000 job cuts. On 18 December reports came out that it was in merger talks with Honda, Japan's second largest carmaker. Five days later the two signed a memorandum to study a joint holding company. In February 2025 Honda proposed to make Nissan its subsidiary instead, Nissan refused, and on 13 February the talks were called off.[^honda]

Investors had cheered the idea of a rescue, but that did not last:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["7201.T"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2024-12-01", end_date="2025-12-31", benchmark_ticker="^N225", convert_currency=False, enforce_source="FinancialModelingPrep")

close = toolkit.get_historical_data()["Close"][["7201.T", "Benchmark"]].astype(float)
close.index = close.index.astype(str)

# both set to 100 at their close on 17 December 2024, the day before the merger reports
rebased = close.loc["2024-12-17":].dropna()
rebased = rebased / rebased.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="stl-then-now" src="/assets/data/article-charts.json" label="Share price of Nissan against the Nikkei 225, 17 December 2024 = 100, to 30 December 2025" code=code_then_now mcp="What were the closing prices of Nissan (7201.T) and the Nikkei 225 (^N225) on 17 and 18 December 2024, 13 February 2025 and 30 December 2025, from FinancialModelingPrep?" %}

**Nissan's shares rose by about a quarter on the day the talks were reported, and by the end of 2025 they were only about a sixth above their level before the reports, while the Nikkei 225 had risen by more than a quarter.** In its year to March 2025 Nissan lost about ¥670 billion, and it went on alone with factory closures and job cuts.

A merger can save a carmaker that is too small to pay for its own new models, as it did for Chrysler in 2009, and it can fail on the question of who will be in charge, as it did for Nissan. Whether the bigger company then earns more on each car is a separate question. For that, the figure I would watch after any car merger is the operating margin over a full cycle, years with a shortage and years with a glut, rather than revenue, which grows on the day the deal closes.

[^treasury]: [US Treasury, "Chrysler restructuring fact sheet", 30 April 2009](https://home.treasury.gov/system/files/136/Chrysler-restructuring-factsheet_043009.pdf){:target="_blank"}
[^close]: [The Christian Science Monitor, "Fiat closes Chrysler deal, with no money down", 10 June 2009](https://www.csmonitor.com/Business/new-economy/2009/0610/fiat-closes-chrysler-deal-with-no-money-down){:target="_blank"}
[^veba]: [CBS News (Associated Press), "Fiat to pay $3.65B for remaining Chrysler shares", 1 January 2014](https://www.cbsnews.com/news/fiat-to-pay-365b-for-remaining-chrysler-shares/){:target="_blank"}
[^junkie]: [Fortune, "Why Fiat Chrysler's CEO may be making the case for a merger", 7 May 2015](https://fortune.com/2015/05/07/fiat-chrysler-automobiles-sergio-marchionne/){:target="_blank"}
[^merger]: [Stellantis, "The merger of FCA and Groupe PSA has been completed", 16 January 2021](https://www.stellantis.com/en/news/press-releases/2021/january/the-merger-of-fca-and-groupe-psa-has-been-completed){:target="_blank"}
[^fy2025]: [Stellantis, "Full Year 2025 Results", 26 February 2026](https://www.stellantis.com/en/news/press-releases/2026/february/full-year-2025-results){:target="_blank"}
[^july2018]: [Reuters via Business Standard, "Fiat Chrysler cuts 2018 outlook, shares tumble", 25 July 2018](https://www.business-standard.com/article/reuters/fiat-chrysler-cuts-2018-outlook-shares-tumble-118072501134_1.html){:target="_blank"}
[^honda]: [Al Jazeera, "Honda, Nissan end merger talks, scuttling $60bn deal", 13 February 2025](https://www.aljazeera.com/news/2025/2/13/honda-nissan-end-merger-talks-scuttling-60bn-deal){:target="_blank"}

### Data and method

**Source:** the yearly accounts of Fiat (to 2013), Fiat Chrysler Automobiles (2014 to 2020) and Stellantis (2021 to 2025), the daily closing prices of the same listed company in Milan (STLAM.MI) and of the FTSE MIB index (FTSEMIB.MI) from 29 April 2009 to 30 December 2025, and those of Nissan Motor (7201.T) and the Nikkei 225 (^N225) from 17 December 2024 to 30 December 2025, are from FinancialModelingPrep. The bankruptcy, the ownership of the new Chrysler, the purchase of the rest of Chrysler, the merger and the Honda talks follow the sources above.

**How the series is built:** the accounts are in euros and the fiscal year is the calendar year. They are those of the one listed company that was renamed twice: Fiat merged into Fiat Chrysler Automobiles in October 2014, and FCA took over PSA and renamed itself Stellantis in January 2021. 2010 is restated without Fiat Industrial, demerged on 1 January 2011, which is why the charts start in 2010. Chrysler is consolidated from 1 June 2011 and PSA from 16 January 2021. Operating income is after restructuring charges and write-downs, so the 2025 margin (-14.5%) is much lower than the adjusted operating margin Stellantis reported (-0.5%). Net debt is total debt minus cash and cash equivalents for the whole group, including the borrowing of its car loan businesses.

**What I did to it:** the operating margin is operating income divided by revenue (5.0% in 2010, 6.9% in 2017 at its highest before the merger, 11.8% in 2023, 2.4% in 2024). The share price is set to 100 at its close of 29 April 2009 (€2.28 on FinancialModelingPrep's adjusted basis) and the FTSE MIB at its close that day (18,904); on 15 January 2021 they stood at 551 and 118, at the peak of 25 March 2024 at 1,191 for the share, and on 30 December 2025 at 415 and 238. Nissan and the Nikkei 225 are set to 100 at their close of 17 December 2024 and stood at 116 and 128 on 30 December 2025. The long chart shows the last close of each week; the numbers in the text come from daily closes.

**Limits:** the share price is adjusted by FinancialModelingPrep for the Fiat Industrial and Ferrari spin-offs and the payouts around the PSA merger, and does not include ordinary dividends, so it shows roughly what a shareholder who reinvested those gained, not the price on the screen at the time. A share price moves with the market and the industry as much as with the company, so the charts show the timing of events, not their effect. Fiat's accounts before 2011 and Stellantis's after 2020 cover different groups of companies, so changes across those years are partly changes in what the group owned.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library ([financial statements docs](/projects/financetoolkit/docs/toolkit)). The Python button on each chart shows the code, and the MCP button has a question that returns the same data.

**Further reading:** Austan Goolsbee and Alan Krueger (2015), "[A Retrospective Look at Rescuing and Restructuring General Motors and Chrysler](https://www.nber.org/papers/w21000){:target="_blank"}", Journal of Economic Perspectives 29(2), by two economists who took part in the decisions; and Thomas Klier and James Rubenstein (2012), "[Detroit Back from the Brink? Auto Industry Crisis and Restructuring, 2008–11](https://www.chicagofed.org/publications/economic-perspectives/2012/2q-klier-rubenstein){:target="_blank"}", Federal Reserve Bank of Chicago Economic Perspectives 36(2), on how Chrysler and GM were restructured and what changed in their factories and costs.

{% include ft-charts-script.html %}
