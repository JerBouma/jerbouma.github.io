---
title: "Ghana's 2022 Default: How a Star Borrower Stopped Paying"
seo_title: "Ghana's 2022 Default: The Cedi, Inflation and the Debt Deals"
date: 2039-05-31 15:00:00 +0200
last_modified_at: 2039-05-31
permalink: /articles/ghana-default-2022
excerpt: "Ghana stopped paying most of its foreign debt on 19 December 2022, after the cedi had lost more than half its value in eleven months and prices had started to rise by about half in a year."
description: "Ghana's 2022 default explained in data: debt above 90% of GDP, a cedi that lost 57% of its value, inflation of 52%, the IMF loan and the Eurobond deal of 2024."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "For fifteen years Ghana was the African country investors lent to most willingly. In one year the money stopped coming, and the people of Accra paid for it at the market stall."
cover:
  image: /assets/images/articles/ghana-default-2022/cover.jpg
  alt: "Large metal bowls heaped with white rice on a market stall in Accra, with dried fish, leafy vegetables and baskets on tables behind them and two women traders standing between the stalls."
  credit: "Rice at Kakomba market, Accra, Ghana, 26 May 2011, photo by Susan Quinn, USAID Africa, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Accra_Market_Rice_2011_B002.jpg"
  position: "50% 55%"
  creator: "Susan Quinn, USAID Africa"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Monday 19 December 2022 Ghana's Ministry of Finance announced that it would stop paying its Eurobonds, its commercial loans and most of the money it owed to other governments. It called this an emergency measure, needed to keep what was left of the central bank's reserves.[^mof] Fifteen years earlier, in 2007, Ghana had been the first country in sub-Saharan Africa after South Africa to sell a bond in dollars to international investors, and for years it was seen as one of the continent's safest bets.

How did a country that investors liked so much end up not paying them? Ghana borrowed more every year, much of it in dollars, and in 2022 the lenders left all at once. The cedi lost more than half its value in eleven months and prices rose by more than half in a year. I follow the episode with the daily price of a dollar in cedis, Ghana's government debt, its reserves and monthly inflation from 2006 to 2025, and compare it with Kenya, which faced the same problem and kept paying.

## Cheap Dollars Built the Debt

After the first bond, more followed. Oil was found off the coast in 2007 and began to flow in 2010, which made lending to Ghana look even safer. The money paid for roads and power plants, but also for years of budget deficits, a costly clean-up of failing banks from 2017 to 2019, and the extra spending of the pandemic. Debt rose faster than the economy:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2006-01-01", end_date="2022-12-31")

# gross government debt as a share of GDP, at home and abroad
debt = economics.get_government_debt_to_gdp_ratio(countries="Ghana")
```
{% endcapture %}
{% include ft-chart.html id="gh22-debt" src="/assets/data/article-charts.json" label="Gross government debt of Ghana as a share of GDP, yearly, 2006 to 2022" code=code_debt mcp="What was the gross government debt of Ghana as a share of GDP in each year from 2006 to 2022 according to the Global Macro Database?" %}

**Between 2007 and 2022 the government's debt went from about a fifth of Ghana's economy to more than nine tenths of it.**

Much of that debt was owed in dollars, while the government collected its taxes in cedis. That works as long as new loans keep coming to pay off the old ones. In 2022 they stopped. The Federal Reserve raised its rates quickly to fight inflation in the United States, and investors pulled money out of the riskier borrowers first. Rating agencies cut Ghana's rating, and by the middle of the year the rate investors asked on its bonds was so high that it could no longer borrow abroad. In July 2022 the government, which had said for months that it would not need one, asked the IMF for a loan.[^mof]

## The Cedi Lost More Than Half Its Value in 2022

Investors who held cedi bonds sold them and took their dollars home, and there were few dollars coming in to replace them. The Bank of Ghana raised its interest rate several times, but it could not stop the fall:

{% capture code_cedi %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

toolkit = Toolkit(["USDGHS"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-01-01", end_date="2023-12-31", benchmark_ticker=None, enforce_source="FinancialModelingPrep")

# the price of one US dollar in cedis at the close of each day
dollar = toolkit.get_historical_data()["Close"].squeeze()

# leave out misprinted closes, more than about 10% away from the median of the five days around them
ratio = dollar / dollar.rolling(5, center=True, min_periods=3).median()
dollar = dollar[ratio.between(0.9, 1.12)]
```
{% endcapture %}
{% include ft-chart.html id="gh22-cedi" src="/assets/data/article-charts.json" label="Price of one US dollar in cedis, daily close, January 2021 to December 2023" code=code_cedi mcp="What was the daily closing price of USDGHS, the US dollar in Ghanaian cedis, from January 2021 to December 2023, and what was it at the end of 2021 and in November 2022?" %}

**From the end of 2021 to November 2022 the cedi lost 57% of its value against the dollar.**

In October 2022 it was the worst-performing of the 148 currencies Bloomberg follows.[^worst] The turn came in December, when the IMF's staff agreed on a programme of about $3 billion, and the cedi won back a good part of its losses in a few weeks. That agreement came with a condition, though. The IMF would only pay out once Ghana's lenders had agreed to bring its debt down to a level it could carry, and within a week of the deal the payments abroad were stopped.

## Prices Rose by More Than Half in a Year

A weaker cedi makes everything Ghana buys abroad dearer, and Ghana buys a lot abroad: much of its rice and wheat, most of its fuel and the parts for its cars and machines. Inflation, the change in prices on a year earlier, rose in every month of 2022:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2019-01-01", end_date="2025-12-31")

# the change in consumer prices on the same month a year earlier
inflation = economics.get_inflation_rate(countries="Ghana", period="monthly")
```
{% endcapture %}
{% include ft-chart.html id="gh22-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in Ghana, monthly, 2021 to 2023 and 2019 to 2025" code=code_inflation mcp="What was the monthly inflation rate of Ghana, the change in consumer prices on a year earlier, from January 2019 to December 2025?" %}

**In December 2022 prices in Ghana were about half as high again as a year before.**

For a family whose pay did not keep up, a cedi bought about a third less than a year earlier. Prices also kept rising quickly long after the cedi's worst months, and inflation was still above 20% at the end of 2024. In the shops, this was the part of the crisis that lasted longest.

## Savers at Home Paid First

Cutting the debt started at home. On 5 December 2022 the government asked banks, insurers and other holders of its cedi bonds to swap them for new ones that paid less interest and ran for longer. Pension funds were left out after the unions threatened a general strike, and the swap closed in February 2023 with about 85% of the bonds taking part.[^dde] With that done, the IMF approved its loan of about $3 billion in May 2023.[^imf] The foreign bondholders came last. In October 2024 they swapped $13 billion of Eurobonds for new bonds worth about 37% less, which took about $5 billion off the debt.[^euro] In the meantime the reserves had run low:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2015-01-01", end_date="2025-12-31")

# total reserves including gold at the end of each year, from millions to billions of dollars
reserves = economics.get_foreign_exchange_reserves(countries="Ghana") / 1_000

# the same reserves in months of imports
months_of_imports = economics.get_reserves_import_cover(countries="Ghana")
```
{% endcapture %}
{% include ft-chart.html id="gh22-reserves" src="/assets/data/article-charts.json" label="Foreign exchange reserves of Ghana at the end of each year in billions of US dollars and in months of imports, 2015 to 2025" code=code_reserves mcp="What were the total reserves including gold of Ghana at the end of each year from 2015 to 2025 according to the World Bank, in US dollars and in months of imports?" %}

**In 2022 Ghana's reserves halved, and at the end of 2023 they paid for less than two months of imports.**

The restructuring spread the cost over the people who had lent to the government, at home and abroad, and the cedi kept falling while it went on: its weakest close came in November 2024, almost two years after the payments stopped. Then it turned. Ghana is Africa's largest gold producer, the price of gold rose sharply, and the Bank of Ghana bought gold from local miners to rebuild its reserves. In 2025 the cedi gained about 40% against the dollar. On 31 December 2025 a dollar cost 10.40 cedis, the reserves stood at $12.1 billion at the end of 2025, almost four months of imports, and inflation was 5.4% in December 2025. How much of the turn came from gold and how much from the programme, the data can't say.

## Then and Now: Kenya Paid and Its Shilling Came Back

Kenya went into 2022 with the same problem. Its first Eurobond, $2 billion, was due in June 2024, and with the market closed investors doubted it could raise the money to repay it. The shilling slid for two years. In February 2024 Kenya sold a new $1.5 billion bond at a yield of 10.37% and used the money to buy back most of the old one.[^kenya] The two currencies took different paths after that:

{% capture code_then %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, Toolkit

economics = Economics(start_date="2021-01-01", end_date="2025-12-31")

inflation = economics.get_inflation_rate(countries=["Ghana", "Kenya"], period="monthly")

def value_in_dollars(ticker):
    """The value of the currency in US dollars, 100 on 31 December 2021, at the close of each Friday."""
    toolkit = Toolkit([ticker], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2021-12-01", end_date="2025-12-31", benchmark_ticker=None, enforce_source="FinancialModelingPrep")
    close = toolkit.get_historical_data()["Close"].squeeze().dropna()
    ratio = close / close.rolling(5, center=True, min_periods=3).median()
    close = close[ratio.between(0.9, 1.12)]
    value = 100 * close.loc[:"2021-12-31"].iloc[-1] / close.loc["2022-01-01":]
    return value.groupby(value.index.asfreq("W-FRI")).tail(1)

currencies = pd.DataFrame({"Ghanaian cedi": value_in_dollars("USDGHS"), "Kenyan shilling": value_in_dollars("USDKES")})
```
{% endcapture %}
{% include ft-chart.html id="gh22-then" src="/assets/data/article-charts.json" label="Value of the cedi and the Kenyan shilling in US dollars, weekly close, 31 December 2021 = 100, to 31 December 2025, and consumer price inflation in Ghana and Kenya, monthly, 2021 to 2025" code=code_then mcp="What was the daily closing price of USDGHS and USDKES from December 2021 to 31 December 2025, and what was the monthly inflation rate of Ghana and Kenya, the change in consumer prices on a year earlier, from January 2021 to December 2025?" %}

**By the end of March 2024 the shilling had won back about a quarter of its value from its low in January, and Kenya's inflation never reached 10%.**

Kenya paid for that with a yield of more than 10% for seven years, and with tax rises that brought protesters onto the streets of Nairobi in June 2024. Ghana, in turn, came out of its default with far less debt. At the end of 2025 the shilling was worth almost nine tenths of what it had been at the end of 2021, and the cedi less than three fifths. Kenya never had to ask its savers to swap their bonds for less, and its prices never rose as fast as Ghana's.

For a country that borrows in dollars, the numbers to watch are the yield on its Eurobonds, its reserves in months of imports and the dates on which its bonds come due. In 2022 they pointed the same way for Ghana and for Kenya. The difference is that Kenya found a lender a few months before its big bond came due, and Ghana did not.

[^mof]: [Ministry of Finance of Ghana, "Suspension of Payments on Selected External Debts of the Government of Ghana", press release (19 December 2022)](https://www.mofep.gov.gh/sites/default/files/news/Suspension-of-Payments-on-Selected-External-Debts-of-The-GoG.pdf){:target="_blank"}
[^worst]: [Bloomberg via MyJoyOnline, "Cedi slumps to world's worst performer versus dollar" (17 October 2022)](https://www.myjoyonline.com/cedi-slumps-to-worlds-worst-performer-versus-dollar){:target="_blank"}
[^dde]: [Reuters via Kitco, "Ghana says domestic debt swap closed with 85% participation" (14 February 2023)](https://www.kitco.com/news/off-the-wire/2023-02-13/update-4-ghana-says-domestic-debt-swap-closed-85-participation){:target="_blank"}
[^imf]: [International Monetary Fund, "IMF Executive Board Approves US$3 Billion Extended Credit Facility Arrangement for Ghana", press release 23/151 (17 May 2023)](https://www.imf.org/en/news/articles/2023/05/17/pr23151-ghana-imf-executive-board-approves-extended-credit-facility-arrangement-for-ghana){:target="_blank"}
[^euro]: [Ministry of Finance of Ghana, press conference on the completion of the exchange offer and consent solicitation (3 October 2024)](https://www.mofep.gov.gh/sites/default/files/speeches/Press_Conference_-_Completion_of_Consent_Solicitations.pdf){:target="_blank"}
[^kenya]: [The Star, "Kenya issues new Sh234 billion Eurobond to pay debt" (13 February 2024)](https://www.the-star.co.ke/business/kenya/2024-02-13-kenya-issues-new-sh234-billion-eurobond-to-pay-debt){:target="_blank"}


### Data and method

**Source:** the daily closing price of a US dollar in Ghanaian cedis (USDGHS) and in Kenyan shillings (USDKES) comes from FinancialModelingPrep, 2019 to 2025 for the cedi and 2021 to 2025 for the shilling. Government debt is gross government debt as a share of GDP from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), 2006 to 2022. Reserves are the World Bank's total reserves including gold, in US dollars (FI.RES.TOTL.CD) and in months of imports (FI.RES.TOTL.MO), at the end of each year from 2015 to 2025. Monthly inflation is the change in consumer prices on the same month a year earlier, as published by the statistics offices of Ghana and Kenya and collected by the International Monetary Fund, 2019 to 2025.

**How the series is built:** the exchange rates are market closes, which move in round steps on many days. Government debt includes what the government owed at home in cedis and abroad in foreign currency. Reserves include gold, which the Bank of Ghana bought in large amounts from 2021 on.

**What I did to it:** the daily series are cleaned of two misprinted closes of the cedi, on 4 October 2024 and 1 October 2025, by leaving out every close more than about 10% away from the median of the five days around it. For the comparison with Kenya, each currency is set to 100 on 31 December 2021 and followed as the value of one unit in dollars, at the close of each Friday. Reserves are divided by 1,000 to show billions.

**Limits:** yearly reserves hide the swings within a year. The monthly inflation index collected by the IMF gives 52.1% for December 2022, a little below the 54.1% the statistics office reported. The events, the debt swaps and the terms of the bonds come from the sources in the notes and are not in the data. What lifted the cedi in 2025, and why Kenya's inflation stayed lower, is my reading; the data shows the timing, not the cause.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the exchange rates from FinancialModelingPrep and the debt, reserves and inflation from the Global Macro Database, the World Bank and the IMF ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** International Monetary Fund, "[Ghana: 2023 Article IV Consultation, First Review Under the Extended Credit Facility Arrangement](https://www.imf.org/en/publications/cr/issues/2024/01/25/ghana-2023-article-iv-consultation-first-review-under-the-extended-credit-facility-544137){:target="_blank"}" (Country Report 24/030, January 2024), on the programme and the debt swaps. Karsten Müller, Chenzi Xu, Mohamed Lehbib and Ziliang Chen, "[The Global Macro Database: A New International Macroeconomic Dataset](https://doi.org/10.3386/w33714){:target="_blank"}" (NBER Working Paper 33714, 2025), on how the yearly series used here are put together.

{% include ft-charts-script.html %}
