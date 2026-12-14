---
title: "How Britain Paid for the First World War"
seo_title: "How Britain Paid for WW1: Taxes Covered 27% of the Cost"
date: 2027-07-06 15:00:00 +0200
last_modified_at: 2027-07-06
permalink: /articles/how-britain-paid-for-first-world-war
excerpt: "The UK's public debt went from 28% of GDP in 1913 to 140% in 1919. Taxes covered 27% of the extra spending of the war years, the rest was borrowed, and prices doubled."
description: "How did Britain pay for WW1? UK public debt rose from 28% of GDP in 1913 to 140% in 1919. Taxes covered 27% of the extra spending, and prices doubled by 1918."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1913 the British state spent an eighth of the country's output. Four years later it spent close to half, and somebody had to pay for the difference."
key_points:
  - "Public spending in the United Kingdom rose from 12.5% of GDP in 1913 to 46.9% in 1917, and taxes covered 27% of the extra spending of 1914 to 1918."
  - "The public debt grew 11 times between 1913 and 1919, from £707 million to £7,777 million, or from 28% to 140% of GDP, while consumer prices more than doubled."
  - "The debt did not come down in peacetime. Falling prices lifted it to 186% of GDP in 1923, and in 1938 it was 153%."
cover:
  image: /assets/images/articles/how-britain-paid-for-first-world-war/cover.jpg
  alt: "A black and white photograph of a warehouse floor covered with long rows of upright 12-inch artillery shells, with a soldier writing in a notebook and a woman worker tightening the top of a shell."
  credit: "Horace Nicholls, 12-inch shells at the National Filling Factory in Chilwell, July 1917, Imperial War Museums (Q 30041), public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:12_inch_shells_at_Chilwell_1917_IWM_Q_30041.jpg"
  position: "50% 60%"
  creator: "Horace Nicholls"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

At the end of 1913 the public debt of the United Kingdom was £707 million, or 28% of GDP. Six years later, at the end of 1919, it was £7,777 million and 140% of GDP.

How did Britain pay for the First World War? Mostly with borrowed money. Taxes covered 27% of the extra spending of the war years, the other 73% was borrowed, and a part of that borrowing was new money, so that prices doubled along the way. How a war is divided between taxes, loans and inflation decides who carries it afterwards. In this case the debt of four years of war was 153% of GDP in 1938, 20 years after it ended. I follow spending, taxes, the debt and prices from 1900 to 1938 in the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}", and set them next to the war that began in 1939.

## Taxes Covered 27% of the Extra Spending

The size of the war shows best in what the state spent against what the country produced. Public spending was 12.5% of GDP in 1913 and receipts, which are mostly taxes, were 12.9%. Spending against receipts, and on the second tab the gap between them:

{% capture code_budget %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Public sector Total Managed Expenditure",
        "Public Sector Total Receipts",
        "Public sector Total Managed Expenditure (as a % of nominal GDP)",
        "Public Sector Total Receipts (as a % of nominal GDP)",
        "Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)",
    ]
)
data.index = data.index.astype(str)
data.columns = ["Spending (£mn)", "Receipts (£mn)", "Spending", "Receipts", "Balance"]

# what the war years cost on top of the spending and receipts of 1913
war = data.loc["1914":"1918"]
extra_spending = war["Spending (£mn)"].sum() - len(war) * data["Spending (£mn)"].loc["1913"]
extra_receipts = war["Receipts (£mn)"].sum() - len(war) * data["Receipts (£mn)"].loc["1913"]
share_taxes = extra_receipts / extra_spending

average_deficit = data["Balance"].loc["1915":"1918"].mean()

data = data.loc["1900":"1930"]
```
{% endcapture %}
{% include ft-chart.html id="ww1-budget" src="/assets/data/article-charts.json" label="Public spending, receipts and the budget balance of the United Kingdom as a share of GDP, 1900 to 1930" code=code_budget mcp="Using the Bank of England's millennium of macroeconomic data, what were the total managed expenditure, the total receipts and the net lending or borrowing of the public sector of the United Kingdom in each year from 1900 to 1930, in millions of pounds and as a share of nominal GDP?" %}

Spending reached 40.2% of GDP in 1915, the first full year of the war, and 46.9% in 1917. Receipts moved far more slowly and were 20.1% of GDP in 1918.

In each of the four years from 1915 to 1918 the state therefore borrowed about a quarter of everything the country produced, 25.8% of GDP on average.

**Over the five years from 1914 to 1918 the state spent £5,871 million more than it would have at the level of 1913, and collected £1,569 million more, which is 27%.** The other 73% was borrowed.

That 27% took a large change in taxation. The standard rate of income tax went from 1 shilling and 2 pence in the pound before the war, which is about 6%, to 6 shillings, or 30%, in 1918.

From 1915 companies paid an excess profits duty on what they earned above their profits from before the war, at 50% at first and at 80% from 1917. Taxes could not be raised as fast as the army spent. Receipts doubled as a share of GDP after 1913, but only by 1921, three years after the fighting stopped.

## The Debt Grew 11 Times in Six Years

What taxes did not cover was borrowed, at home and in the United States. The debt as a share of GDP, with the debt in pounds on the second tab, the yield on government bonds on the third and the debt ratio up to 2025 on the fourth:

{% capture code_debt %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "UK Public sector debt",
        "UK Public sector debt (as a % of nominal GDP: measure 1)",
        "Consols / long-term government bond yields",
    ]
)
data.index = data.index.astype(str)
data.columns = ["Debt", "Debt to GDP", "Consol yield"]

times_larger = data["Debt"].loc["1919"] / data["Debt"].loc["1913"]
highest_yield = data["Consol yield"].loc["1900":"1938"].idxmax()

# the debt ratio up to 2025: the millennium data ends in 2016, the Global Macro Database carries on
millennium_ratio = data["Debt to GDP"].loc["1900":"2016"]
recent = Economics(start_date="2016-01-01", end_date="2025-12-31")
recent_ratio = recent.get_government_debt_to_gdp_ratio(countries="United Kingdom")

data = data.loc["1900":"1938"]
```
{% endcapture %}
{% include ft-chart.html id="ww1-debt" src="/assets/data/article-charts.json" label="Public sector debt of the United Kingdom as a share of GDP and in millions of pounds, and the yield on consols, 1900 to 1938, and the debt as a share of GDP, 1900 to 2025" code=code_debt mcp="How did the public sector debt of the United Kingdom change from 1900 to 1938 in the Bank of England's millennium of macroeconomic data, as a share of nominal GDP (measure 1) and in millions of pounds, and what was the yield on consols in those years? How did that share of GDP change from 1938 to 2016? And what was the government debt to GDP ratio of the United Kingdom in each year from 2016 to 2025 in the Global Macro Database?" %}

**Between the end of 1913 and the end of 1919 the debt grew 11 times, from £707 million to £7,777 million.**

Against GDP it went from 28% to 140%, a smaller step, because nominal GDP itself more than doubled with the rise in prices.

Most of it was raised from the British public in three large War Loans. The first, in November 1914, paid 3.5%. The second, in June 1915, paid 4.5%, and the third, in January 1917, paid 5%. Holders of the earlier loans could convert into the new one each time, so that the higher coupon came to apply to most of what had been lent before.

The yield on consols, the perpetual bonds that stood for the state's long-term borrowing cost, rose from 3.4% in 1913 to 4.6% in 1917. So the debt became more expensive while it grew. That mattered little while the war lasted and a great deal after it, because the 5% War Loan of 1917 stayed on the books at that coupon until 1932.

After the Second World War the ratio went far higher than the 140% of 1919, to 259% of GDP in 1946. It then fell to 23% in 1990, and in 2025 the debt was 102% of GDP.

## Prices Doubled Before the War Ended

The third source was new money. The government also borrowed from the banks and from the Bank of England, which creates money, and from August 1914 the Treasury printed its own notes of £1 and 10 shillings. Prices and money with 1913 at 100, and on the second tab the yearly inflation:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Consumer price index",
        "Broad Money",
        "Notes and coin in circulation",
        "Consumer price inflation",
    ]
)
data.index = data.index.astype(str)
data.columns = ["Consumer prices", "Broad money", "Notes and coin", "Inflation"]

average_inflation = data["Inflation"].loc["1915":"1920"].mean()

# as an index with 1913 at 100
index = data[["Consumer prices", "Broad money", "Notes and coin"]]
index = (index / index.loc["1913"] * 100).loc["1900":"1930"]
inflation = data["Inflation"].loc["1900":"1930"]
```
{% endcapture %}
{% include ft-chart.html id="ww1-prices" src="/assets/data/article-charts.json" label="Consumer prices, broad money and notes and coin in the United Kingdom as an index, and consumer price inflation, 1900 to 1930" code=code_prices mcp="Using the Bank of England's millennium of macroeconomic data, how did the consumer price index, broad money and notes and coin in circulation of the United Kingdom change from 1900 to 1930, each as an index with 1913 at 100, and what was consumer price inflation in each year?" %}

**Consumer prices in 1918 were 2.1 times their level of 1913, and broad money, which is notes and coin plus bank deposits, had grown just as much.** Notes and coin alone were 2.9 times their level of 1913. Prices kept rising after the armistice and peaked in 1920 at 2.6 times the level of 1913, after six years in which inflation averaged 17.2%.

Inflation works as a tax on everyone who holds money or is owed a fixed amount. A consol bought in 1913 paid the same coupon in 1920 in pounds that bought less than half as much, and no yield on offer during the war came near an inflation rate of 17%. Workers did better than lenders. Unemployment was below 1% from 1915 to 1918, a labour shortage of the kind that [doubled English real wages after the Black Death](/articles/black-death-economic-effects), and earnings rose with prices. The data shows how far money and prices rose together, but it cannot say how much of the inflation came from the borrowing. Shipping losses and scarce imports pushed prices up as well.

## Falling Prices Lifted the Debt to 186% of GDP

The budget was back in surplus in 1920, and the debt in pounds hardly moved after that. The debt ratio rose anyway. Debt and nominal GDP with 1920 at 100, with GDP split into output and prices on the second tab and my estimate of the interest on the third:

{% capture code_after %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "UK Public sector debt",
        "UK Public sector debt (as a % of nominal GDP: measure 1)",
        "Nominal UK GDP at market prices (£mn)",
        "GDP deflator at market prices",
        "Central Government Gross Debt (Financial year end, market value £mn)",
        "Consols / long-term government bond yields",
        "Public Sector Total Receipts (as a % of nominal GDP)",
    ]
)
data.index = data.index.astype(str)
data.columns = ["Debt", "Debt to GDP", "Nominal GDP", "Deflator", "Market value", "Consol yield", "Receipts"]
data["Real GDP"] = data["Nominal GDP"] / data["Deflator"]

# a consol is a perpetual bond, so its yield times its market price is the coupon paid on it
data["Interest"] = data["Market value"] * data["Consol yield"] / data["Nominal GDP"]
interest_share_of_receipts = data["Interest"] / data["Receipts"]

change_to_1923 = data.loc["1923"] / data.loc["1920"] - 1
change_to_1938 = data.loc["1938"] / data.loc["1920"] - 1

# as an index with 1920 at 100
index = data[["Debt", "Nominal GDP", "Real GDP", "Deflator"]]
index = (index / index.loc["1920"] * 100).loc["1920":"1938"]
interest = data["Interest"].loc["1913":"1938"]
```
{% endcapture %}
{% include ft-chart.html id="ww1-after" src="/assets/data/article-charts.json" label="Public sector debt, nominal GDP, real GDP and the GDP deflator of the United Kingdom, 1920 to 1938, and the estimated interest on the debt as a share of GDP, 1913 to 1938" code=code_after mcp="Using the Bank of England's millennium of macroeconomic data, how did the public sector debt, nominal GDP and the GDP deflator of the United Kingdom change from 1920 to 1938, each as an index with 1920 at 100, and what were the consol yield and the market value of central government gross debt from 1913 to 1938?" %}

**Between 1920 and 1923 the debt rose 0.6% and nominal GDP fell 32%, which took the debt from 126% to 186% of GDP.**

Most of that fall was prices. The GDP deflator, the price of everything produced, fell 27.2% and output fell 6.5%. The Bank of England had raised its rate to 7% in April 1920 to stop the inflation, and the government wanted the pound back on gold at its rate from before the war, which it reached in 1925. Both needed lower prices.

For the taxpayer this was the most expensive combination there is. The debt had been borrowed in the cheap pounds of 1917 and 1918, at 5%, and it was serviced in pounds that bought more each year. I estimate the interest at 7.7% of GDP in 1923, against 0.7% in 1913, which is about 30% of everything the state collected. After the war, taxpayers paid back part of what the lenders had lost during it.

The ratio did not come down in the years that followed. It was 190% of GDP in 1933, its highest value between the wars, and 153% in 1938, when the debt in pounds was 7.5% higher than in 1920 and prices were 31.6% lower.

The interest bill came down when the government converted the 5% War Loan into a 3.5% stock in 1932.

## Then and Now: the Second War Was Taxed Twice as Hard

Britain entered the Second World War with the debt of the first one, and paid for it differently. The two wars by years since the last year of peace, with receipts on the first tab, consumer prices on the second and the consol yield on the third:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Public sector Total Managed Expenditure",
        "Public Sector Total Receipts",
        "Public Sector Total Receipts (as a % of nominal GDP)",
        "Consumer price index",
        "Consols / long-term government bond yields",
        "UK Public sector debt (as a % of nominal GDP: measure 1)",
    ]
)
data.index = data.index.astype(str)
data.columns = ["Spending (£mn)", "Receipts (£mn)", "Receipts", "Consumer prices", "Consol yield", "Debt to GDP"]

# the share of the extra spending of the war years that extra receipts covered
war = data.loc["1939":"1945"]
extra_spending = war["Spending (£mn)"].sum() - len(war) * data["Spending (£mn)"].loc["1938"]
extra_receipts = war["Receipts (£mn)"].sum() - len(war) * data["Receipts (£mn)"].loc["1938"]
share_taxes = extra_receipts / extra_spending

# both wars over the eight years from the last year of peace
first, second = data.loc["1913":"1920"], data.loc["1938":"1945"]
receipts = pd.DataFrame({"First World War": list(first["Receipts"]), "Second World War": list(second["Receipts"])})
prices = pd.DataFrame(
    {
        "First World War": list(first["Consumer prices"] / first["Consumer prices"].iloc[0] * 100),
        "Second World War": list(second["Consumer prices"] / second["Consumer prices"].iloc[0] * 100),
    }
)
yields = pd.DataFrame({"First World War": list(first["Consol yield"]), "Second World War": list(second["Consol yield"])})
```
{% endcapture %}
{% include ft-chart.html id="ww1-then-now" src="/assets/data/article-charts.json" label="Public sector receipts as a share of GDP, consumer prices and the consol yield of the United Kingdom in the eight years from 1913 and from 1938" code=code_then_now mcp="Using the Bank of England's millennium of macroeconomic data, how did the total receipts of the public sector of the United Kingdom as a share of nominal GDP, the consumer price index and the yield on consols change from 1938 to 1945, compared with 1913 to 1920?" %}

**From 1939 to 1945 extra receipts covered 48% of the extra spending, against 27% from 1914 to 1918.**

Receipts rose from 25.3% of GDP in 1938 to 39.5% in 1945, with a standard rate of income tax of 50% from 1941.

The deficits were as large as in the first war, about a quarter of GDP in each year from 1940 to 1944, because spending went higher too, to 62.3% of GDP in 1944.

The other two lines changed more. Consumer prices rose 55.5% between 1938 and 1945, where they had risen 164% between 1913 and 1920.

The consol yield fell from 3.4% to 2.9%, where it had risen to 5.4%. The government rationed goods, controlled prices and capital, and borrowed at 3% or less for the whole war. John Maynard Keynes had argued for much of this in 1940 in "How to Pay for the War".

If you look at a government with a sudden, very large bill, this comparison points to three series to follow: the share of the extra spending that taxes cover, the yield at which the rest is borrowed, and the growth of money next to prices. In the first war all three went the wrong way, and the cost came afterwards, as an interest bill of 30% of receipts while prices fell. The second war left an even larger debt, 242% of GDP in 1945, but at a coupon that the budget could carry. I would add that a low coupon only helps the taxpayer when prices do not fall afterwards, and letting them fall was a choice the governments of the 1920s made themselves.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly, 1900 to 1945 (the debt ratio up to 2016): public sector expenditure, receipts and net lending, public sector debt, nominal GDP, the GDP deflator, the consumer price index, broad money, notes and coin, the consol yield and the market value of central government debt. For 2016 to 2025, the government debt to GDP ratio of the [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"}, yearly.

**How the series is built:** spending is total managed expenditure and receipts are total public sector receipts, both by calendar year. The debt is at face value at the end of the calendar year, and the ratio is the dataset's first measure, on the nominal GDP of the United Kingdom within its borders of the time. The consol yield is the coupon of 2.5% divided by the yearly average market price.

**What I did to it:** the cost of the war is the spending of 1914 to 1918 above five times the spending of 1913, and the share of taxes is the receipts above five times those of 1913 divided by that cost. The second war is measured the same way, for 1939 to 1945 against 1938. Real GDP is nominal GDP divided by the deflator. The interest is estimated as the market value of the central government's debt times the consol yield. Prices, money and the post-war series are rebased to 1913 or 1920 at 100.

**Limits:** measuring against 1913 in pounds ignores that prices rose, so the true extra spending is somewhat smaller and the share of taxes with it; with 1919 included, the share is 34%. The debt grew by more than the deficits add up to, because Britain also borrowed to lend to its allies and dominions, about £1.7 billion by March 1919, which is not spending in these accounts, and sold stock below its face value. The interest charge is an estimate and not a figure from the public accounts. The tax rates, the War Loans, Bank Rate and the return to gold are from the historical literature and are not in the dataset.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Anson, Norma Cohen, Alastair Owens and Daniel Todman, "[Your country needs funds: the extraordinary story of Britain's early efforts to finance the First World War](https://bankunderground.co.uk/2017/08/08/your-country-needs-funds-the-extraordinary-story-of-britains-early-efforts-to-finance-the-first-world-war/){:target="_blank"}" (Bank Underground, 2017), on the War Loan of 1914, of which the public took less than a third. Theo Balderston, "[War finance and inflation in Britain and Germany, 1914-1918](https://ideas.repec.org/a/bla/ehsrev/v42y1989i2p222-244.html){:target="_blank"}" (Economic History Review, 1989), which compares how the two countries borrowed and why prices rose less in Britain.

{% include ft-charts-script.html %}
