---
title: "How Britain Paid for the First World War"
seo_title: "How Britain Paid for WW1: Taxes Covered 27% of the Cost"
date: 2027-07-06 15:00:00 +0200
last_modified_at: 2027-07-06
permalink: /articles/how-britain-paid-for-first-world-war
excerpt: "Britain paid for the First World War mostly with borrowed money and rising prices, and the bill came due in the slump that followed."
description: "How did Britain pay for WW1? UK public debt rose from 28% of GDP in 1913 to 140% in 1919. Taxes covered 27% of the extra spending, and prices doubled by 1918."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In August 1914 Britain went to war expecting a short one. It lasted more than four years, and how the country paid for it shaped its budget for the twenty years that followed."
cover:
  image: /assets/images/articles/how-britain-paid-for-first-world-war/cover.jpg
  alt: "A black and white photograph of a warehouse floor covered with long rows of upright 12-inch artillery shells, with a soldier writing in a notebook and a woman worker tightening the top of a shell."
  credit: "Horace Nicholls, 12-inch shells at the National Filling Factory in Chilwell, July 1917, Imperial War Museums (Q 30041), public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:12_inch_shells_at_Chilwell_1917_IWM_Q_30041.jpg"
  position: "50% 60%"
  creator: "Horace Nicholls"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 1914 the British state was a small one. It paid for the navy, the army, the courts and the first old-age pensions, and it spent about an eighth of what the country produced. London was the financial centre of the world, the pound was as good as gold, and the government could borrow for the long term at little more than 3%. When war with Germany came in August, many people expected it to be over by Christmas.

It lasted more than four years, and it cost far more than anyone had planned for. A government with a bill that large has three ways to pay it: it can tax, it can borrow, or it can create money and let rising prices do part of the work. Each of those puts the cost on different people, and at a different moment. This is the story of how Britain divided it, and of why the part that was borrowed weighed most heavily after the fighting had stopped.

## A Short War That Kept Getting More Expensive

The army that went to France in 1914 was small, and by 1916 Britain had millions of men in uniform, conscription and factories that worked day and night on shells. All of it was paid for by the state. Public spending against receipts, which are mostly taxes, and on the second tab the gap between them:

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

**Within two years the state was spending close to half of everything the country produced.**

The government did raise taxes, and by a lot. By 1918 the standard rate of income tax was five times its level before the war. Next to that, from 1915 companies paid an excess profits duty on what they earned above their profits from before the war, and most of that extra profit went to the state by the end. Firms that made shells, ships and uniforms did very well out of the war, and this was meant to make sure the state got a large part of it.

Still, taxes could not be raised as fast as the army spent. New taxes take time to set up and collect, and a government that taxes too hard in wartime risks the support it needs. Over the five years of war the extra taxes paid for a little more than a quarter of the extra spending, and the rest had to come from somewhere else.

## The Bank of England Secretly Filled the Gap

What taxes did not cover was borrowed, mostly from the British public and later also in the United States. The debt as a share of GDP, with the debt in pounds on the second tab, the yield on government bonds on the third and the debt ratio up to 2025 on the fourth:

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

**By the end of 1919 the state owed about eleven times what it had owed before the war.**

The first big War Loan, in November 1914, went badly. The public bought less than a third of what the Treasury had hoped to raise. The Financial Times reported that the loan was oversubscribed, while the Bank of England plugged the gap itself and hid the bonds in its books under the names of its chief cashier and his deputy.[^warloan] A failure in public would have been bad news for a country that had to borrow so much more.

The later loans were made more attractive instead, with a higher interest rate each time, up to 5% for the War Loan of January 1917. Holders of the earlier loans could switch into the new one, so the higher rate spread to most of what had been lent before. The state borrowed more and more, and on dearer terms each time. While the war lasted that mattered little next to winning it. After the war it mattered a great deal.

Britain would carry an even larger debt after the Second World War, but it came down over the decades that followed. In 2025 the debt was about as large as the economy, at 102% of GDP.

## Paper Money Paid Part of the Bill

The third way to pay was new money. From August 1914 the Treasury printed its own notes of £1 and 10 shillings. The government also borrowed from the banks and from the Bank of England, and that lending created new deposits. Prices and money with 1913 at 100, and on the second tab the yearly inflation:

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

**By the last year of the war prices had doubled, and the amount of money in the country had grown just as fast.**

Rising prices work like a tax on everyone who holds money or is owed a fixed sum, such as savers and the holders of government bonds, whose interest bought less and less in the shops, and Parliament never had to vote on it. Workers did better. With so many men in the army there was hardly anyone out of work, a shortage of labour of the kind that [doubled English real wages after the Black Death](/articles/black-death-economic-effects), and earnings rose with prices.

The data shows money and prices rising together, but it cannot say how much of the inflation came from the borrowing. Shipping losses and scarce imports pushed prices up as well.

## Peace Made the Debt Heavier

The fighting stopped in November 1918, and by 1920 the budget was back in surplus. The debt in pounds hardly moved after that, and the debt ratio rose anyway. Debt and nominal GDP with 1920 at 100, with GDP split into output and prices on the second tab and my estimate of the interest on the third:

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

**In the slump after the war the debt stayed the same in pounds and still grew heavier.**

Prices kept climbing for more than a year after the armistice. In the spring of 1920 the Bank of England raised its rate sharply to stop them, and the government wanted the pound back on gold at its value from before the war, which it reached in 1925. Both needed prices to fall, and they did. Prices fell, unemployment rose sharply in the slump of 1921, and the economy measured in pounds shrank while the debt did not. By 1923 the debt was close to twice the size of the economy.

For the taxpayer this was the most expensive combination there is. The debt had been borrowed in the cheap pounds of the war years, at high rates, and it was serviced in pounds that bought more each year. By my estimate the interest took about 30% of everything the state collected. After the war, taxpayers paid back to the bondholders part of what inflation had taken from them during it.

The relief came only in 1932. Neville Chamberlain, then Chancellor of the Exchequer, asked the holders of the War Loan of 1917 to accept a lower rate or be repaid in cash, and appealed to their "good sense and patriotism".[^conversion] The conversion went ahead, and the interest bill came down.

## Then and Now: The Second War Was Paid for Differently

Britain entered the Second World War with the debt of the first one still on its books, and it went about the bill in another way. The two wars by years since the last year of peace, with receipts on the first tab, consumer prices on the second and the consol yield on the third:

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

**In the second war extra taxes covered close to half of the extra spending, nearly twice the share of the first.**

Income tax went far higher than in the first war, and the deficits were still as large, because spending went even higher. The difference was in the other two lines. Food and clothing were rationed and prices and the movement of capital were controlled, so prices rose by about half over the war years, where they had more than doubled the first time. The government also borrowed far more cheaply than in the first war, from beginning to end. John Maynard Keynes had argued for much of this in 1940, in his pamphlet "How to Pay for the War".

If you look at a government with a sudden, very large bill, this comparison points to three things to follow: the share of the extra spending that taxes cover, the rate at which the rest is borrowed, and how fast money grows next to prices. In the first war all three went the wrong way, and most of the cost came afterwards. The second war left an even larger debt, but at a rate the budget could carry. I would add that a low rate only helps the taxpayer when prices don't fall afterwards, and letting them fall was a choice the governments of the 1920s made themselves.


[^warloan]: [Anson, Cohen, Owens and Todman, "Your country needs funds" (Bank Underground, 2017)](https://bankunderground.co.uk/2017/08/08/your-country-needs-funds-the-extraordinary-story-of-britains-early-efforts-to-finance-the-first-world-war/){:target="_blank"}
[^conversion]: [Hansard, House of Commons, "Five Per Cent. War Loan (Conversion)", 30 June 1932](https://api.parliament.uk/historic-hansard/commons/1932/jun/30/me-chamberlains-statement){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly, 1900 to 1945 (the debt ratio up to 2016): public sector expenditure, receipts and net lending, public sector debt, nominal GDP, the GDP deflator, the consumer price index, broad money, notes and coin, the consol yield and the market value of central government debt. For 2016 to 2025, the government debt to GDP ratio of the [Global Macro Database](https://www.globalmacrodata.com){:target="_blank"}, yearly.

**How the series is built:** spending is total managed expenditure and receipts are total public sector receipts, both by calendar year. The debt is at face value at the end of the calendar year, and the ratio is the dataset's first measure, on the nominal GDP of the United Kingdom within its borders of the time. The consol yield is the coupon of 2.5% divided by the yearly average market price.

**What I did to it:** the cost of the war is the spending of 1914 to 1918 above five times the spending of 1913, and the share of taxes is the receipts above five times those of 1913 divided by that cost. The second war is measured the same way, for 1939 to 1945 against 1938. Real GDP is nominal GDP divided by the deflator. The interest is estimated as the market value of the central government's debt times the consol yield. Prices, money and the post-war series are rebased to 1913 or 1920 at 100.

**Limits:** measuring against 1913 in pounds ignores that prices rose, so the true extra spending is somewhat smaller and the share of taxes with it; with 1919 included, the share is 34%. The debt grew by more than the deficits add up to, because Britain also borrowed to lend to its allies and dominions, about £1.7 billion by March 1919, which is not spending in these accounts, and sold stock below its face value. The interest charge is an estimate and not a figure from the public accounts. The tax rates, the War Loans, Bank Rate and the return to gold are from the historical literature and are not in the dataset.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads this dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Michael Anson, Norma Cohen, Alastair Owens and Daniel Todman, "[Your country needs funds: the extraordinary story of Britain's early efforts to finance the First World War](https://bankunderground.co.uk/2017/08/08/your-country-needs-funds-the-extraordinary-story-of-britains-early-efforts-to-finance-the-first-world-war/){:target="_blank"}" (Bank Underground, 2017), on the War Loan of 1914, of which the public took less than a third. Theo Balderston, "[War finance and inflation in Britain and Germany, 1914-1918](https://ideas.repec.org/a/bla/ehsrev/v42y1989i2p222-244.html){:target="_blank"}" (Economic History Review, 1989), which compares how the two countries borrowed and why prices rose less in Britain.

{% include ft-charts-script.html %}
