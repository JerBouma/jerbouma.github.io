---
title: "Consols History: 263 Years of Britain's Perpetual Bond"
date: 2033-05-24 15:00:00 +0200
last_modified_at: 2030-12-31
permalink: /articles/consols-history
excerpt: "For 263 years Britain paid interest on a loan it never had to repay. Wars knocked its price down and it came back, but the inflation after 1945 cost its holders most of their money."
description: "The history of consols, Britain's perpetual bond, in data: a yield between 2.26% and 5.93% for 246 years, 15.17% in 1974, a real loss of 78% from 1946 to 1974 and repayment in 2015."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A bond that never has to be repaid is the purest bet on interest rates and prices there is. Britain's version paid out for more than two and a half centuries, through wars, a gold standard and one long inflation."
cover:
  image: /assets/images/articles/consols-history/cover.jpg
  alt: "A crowded hall in the Bank of England in the nineteenth century, with clerks at a counter on the left and men and women in coats, shawls and bonnets waiting to collect the interest on their government stock."
  credit: "Dividend Day at the Bank of England, George Elgar Hicks (1824 to 1914), National Trust collection, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:George_Elgar_Hicks_(1824-1914)_-_Dividend_Day_at_the_Bank_of_England_-_207840_-_National_Trust.jpg"
  position: "50% 50%"
  creator: "George Elgar Hicks"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the summer of 2015 the British government paid back the last of its consols, a loan it had never been obliged to repay. The stock went back to debt first issued in 1752, when George II was on the throne, and for all the years in between its holders had collected their interest from the Bank of England, as the nineteenth-century crowd in the painting above is doing.[^repaid] Nobody had been promised their money back, only the interest, for as long as the government chose to pay it.

What does it pay to lend to a government forever, and who loses when it goes wrong? A consol is the simplest long bond there is: a fixed amount of interest and nothing else, so its price shows what a change in interest rates or inflation does to a promise that runs for decades. I follow it through the Bank of England's yearly data from the early 1700s to 2015, and then through the long British government bonds that took its place.

## A Loan That Never Had to Be Repaid

A consol, short for consolidated annuity, paid a fixed interest every year on its nominal amount, the sum printed on the stock. The government could buy it back at that nominal amount whenever it wished, but it never had to. Its yield is therefore simply the yearly interest divided by the price. The yield over three centuries, in which only the last part looks different:

{% capture code_yield %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series="Consols / long-term government bond yields")
consols = data.loc["1703":"2015"].iloc[:, 0]

quiet = consols.loc["1715":"1960"]
lowest, highest, average = quiet.min(), quiet.max(), quiet.mean()
years_above_6_percent = consols[consols > 0.06].index
record = consols.idxmax(), consols.max()
```
{% endcapture %}
{% include ft-chart.html id="csl-yield" src="/assets/data/article-charts.json" label="Yield on British consols and the long-term government loans before them, average of each year, 1703 to 2015" code=code_yield mcp="What was the yield on consols or long-term government bonds in the United Kingdom in each year from 1703 to 2015 according to the Bank of England's millennium of macroeconomic data?" %}

**For two and a half centuries, lending to Britain forever paid about 3.5% a year.**

The line barely moves for most of that time. Borrowing was dearer in the early 1700s, while the government borrowed heavily for the War of the Spanish Succession, and the highest point of the long calm came in 1798, in the war with revolutionary France. Even then the yield stayed below 6%.

## Wars Were Paid For by Selling Cheap

The interest on a consol was fixed at £3 a year for every £100 nominal, so whenever the yield moved, it was the price that had moved. Turning the yield around gives the price, and the price shows the wars better than the yield does:

{% capture code_price %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(series="Consols / long-term government bond yields")
consols = data.loc["1756":"1879"].iloc[:, 0]

# the price of 100 pounds nominal of a consol that pays 3 pounds a year
price = 3 / consols

fall_1792_to_1798 = price.loc["1798"] / price.loc["1792"] - 1
fall_1775_to_1784 = price.loc["1784"] / price.loc["1775"] - 1
nominal_debt_per_100_pounds_raised = 100 / price.loc["1798"] * 100
highest_price = price.idxmax(), price.max()
```
{% endcapture %}
{% include ft-chart.html id="csl-price" src="/assets/data/article-charts.json" label="Price of 100 pounds nominal of 3 percent consols, average of each year, 1756 to 1879, calculated from the yield" code=code_price mcp="What was the yield on consols in the United Kingdom in each year from 1756 to 1879 according to the Bank of England's millennium of macroeconomic data, and what price of a 3 percent consol does each yield imply?" %}

**In the first five years of war with revolutionary France the price of a consol fell from about £90 to about £50.**

Britain paid for its wars largely by borrowing, and every year of fighting brought new loans that buyers would only take at a lower price, as during the American War of Independence a few years earlier. A government that sells its stock at half the nominal amount promises to pay interest on roughly twice the money it receives. That is a simplification, since the loans of those years came in several forms, but it explains why the debt that Britain carried after the defeat of Napoleon in 1815 was so large on paper.

In peace the price climbed back to about £100 by the middle of the nineteenth century, and there it met a ceiling. The government had the right to repay consols at £100, so nobody would pay much more than that. When the price did go above £100 in the 1880s, the chancellor George Goschen used that right. His conversion of 1888 replaced the 3% consols with a stock that paid less. From 1903 it paid 2.5%, and as the 2.5% Consolidated Stock it lasted until 2015. So the holder carried the full loss when interest rates rose, and the borrower took most of the gain when they fell.

## Under the Gold Standard, a High Bank Rate Would Pass

Next to this long yield stood a short one. Bank Rate was the rate at which the Bank of England lent to the money market for weeks or months, and in the nineteenth century the Bank used it to defend the pound, which could be exchanged for a fixed amount of gold. The two rates together:

{% capture code_bankrate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Consols / long-term government bond yields", "Bank Rate (%, calendar year average)"]
)
data = data.loc["1756":"2015"]
data.columns = ["Consol yield", "Bank Rate"]

# the consol yield minus Bank Rate, in percentage points
gap = (data["Consol yield"] - data["Bank Rate"]) * 100

gold_standard = data.loc["1822":"1913"]
yearly_change = data.loc["1821":"1913"].diff().std() * 100
years_bank_rate_above = (gap.loc["1822":"1913"] < 0).sum()
gap_2009_to_2014 = gap.loc["2009":"2014"].mean()
```
{% endcapture %}
{% include ft-chart.html id="csl-bankrate" src="/assets/data/article-charts.json" label="Yield on consols and Bank Rate in the United Kingdom, average of each year, 1756 to 2015, and the gap between the two in percentage points" code=code_bankrate mcp="What were the yield on consols and the calendar year average of Bank Rate in the United Kingdom in each year from 1756 to 2015 according to the Bank of England's millennium of macroeconomic data, and what was the gap between the two?" %}

**Under the gold standard, Bank Rate jumped up and down from year to year, and the consol yield hardly followed.**

When gold flowed out of the country, the Bank raised its rate to protect its reserve, sometimes to 7% or more, and lowered it once the gold came back. Consol holders seem to have looked straight through those moves. A long yield is roughly the short rate that lenders expect on average over a very long time, and as long as the pound was tied to gold a high Bank Rate was something that would be over within months. That is my reading of the two lines. The data shows how little the long yield reacted, but the reason is not in it.

In most of those years a short loan was even dearer than one that never ended. At the very end the order flipped as far as it ever did: after the financial crisis of 2008 Bank Rate sat at half a percent for years, while consols kept paying almost 4 percentage points more.

## Peace and Inflation Did What No War Had Done

In 1946, the year after the Second World War ended, the consol yield was the lowest it had been since 1900. At a yield that low the price of a bond without an end date is at its most fragile, because even a small rise in yield takes a large bite out of it. What that meant for the price of the 2.5% consols, and for what a holder had left after inflation:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=["Consols / long-term government bond yields", "Consumer price index"]
)
data.index = data.index.astype(str).astype(int)
consols, consumer_prices = data.iloc[:, 0], data.iloc[:, 1]

# the price of 100 pounds nominal of a consol that pays 2.5 pounds a year
price = (2.5 / consols).loc[1903:2014]

# what a holder had who put the interest of each year back into consols, 1946 = 100
with_interest = pd.Series(index=range(1946, 2015), dtype=float)
with_interest[1946] = 100.0
for year in range(1947, 2015):
    with_interest[year] = with_interest[year - 1] * (price[year] + 2.5) / price[year - 1]

# both after consumer price inflation, 1946 = 100
prices_since_1946 = consumer_prices / consumer_prices[1946]
real_price = (price / price[1946] * 100 / prices_since_1946).loc[1946:2014]
real_with_interest = (with_interest / prices_since_1946).loc[1946:2014]

price_fall = price[1974] / price[1946] - 1
first_year_ahead = real_with_interest.loc[1947:][real_with_interest.loc[1947:] > 100].index[0]
loss_for_one_point = 2.5 / (consols[1946] + 0.01) / (2.5 / consols[1946]) - 1
```
{% endcapture %}
{% include ft-chart.html id="csl-real" src="/assets/data/article-charts.json" label="Price of 2.5 percent consols in pounds per 100 pounds nominal, 1903 to 2014, and the price and the value with interest after consumer price inflation, 1946 to 2014, with 1946 at 100" code=code_real mcp="What were the yield on consols and the consumer price index in the United Kingdom in each year from 1903 to 2014 according to the Bank of England's millennium of macroeconomic data, and what price of a 2.5 percent consol does each yield imply?" %}

**A holder who bought in 1946 and put every interest payment back into consols had lost about four fifths of their buying power by 1974.**

This time the cause was inflation. Inflation in Britain picked up from the 1960s, and by 1974, a year after the oil price had quadrupled, the consol yield was higher than at any time in its history and £100 nominal sold for less than £20. The falls in the wars had been large too, but everybody could see why they happened, and the price came back once the fighting stopped. This one came in peacetime, from a rise in prices that a yield of just over 2.5% had left no room for.

The price of 1946 never returned while the stock was traded. What saved the patient holder was the interest: at a yield of 15% every pound of it bought almost six times as much stock as in 1946, and from the mid-1970s the value with interest reinvested started to rise. It took until 1998, more than half a century after the start, before that holder had the buying power of 1946 again. Someone who had spent the interest never got there.

## Cheap Borrowing Finally Ended the Consols

By the 1990s consols were a small leftover of the national debt, and the government borrowed with bonds that had a date of repayment. What finally ended them was the fall in the yield on those dated bonds:

{% capture code_redeem %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1086-01-01")

data = economics.get_millennium_of_macroeconomic_data(
    series=[
        "Consols / long-term government bond yields",
        "10 year/medium-term government bond yields",
        "Bank Rate (%, calendar year average)",
    ]
)
data = data.loc["1990":"2015"]

ten_year = data["10 year/medium-term government bond yields"]
first_year_below_4_percent = ten_year[ten_year < 0.04].index[0]

# the price of 100 pounds nominal that the consol yield of 2014 implies
implied_price_2014 = 2.5 / data.loc["2014", "Consols / long-term government bond yields"]
```
{% endcapture %}
{% include ft-chart.html id="csl-redeem" src="/assets/data/article-charts.json" label="Yield on consols, yield on 10-year British government bonds and Bank Rate, average of each year, 1990 to 2015" code=code_redeem mcp="What were the yield on consols, the 10-year government bond yield and the calendar year average of Bank Rate in the United Kingdom in each year from 1990 to 2015 according to the Bank of England's millennium of macroeconomic data?" %}

**Once the government could borrow for ten years at less than it paid on its oldest debt, repaying that debt made sense.**

After the crisis of 2008 the yield on ten-year gilts fell below 4% and kept falling. In the autumn of 2014 the Treasury announced it would repay the 4% Consols that Winston Churchill had issued as chancellor in 1927, and called it the first repayment of such a bond in 67 years.[^first] The 3.5% War Loan, which went back to the borrowing of the First World War, followed early in 2015, with more than 120,000 holders, by far the most of any British government bond.[^warloan]

The 2.5% consols came last, and they needed Parliament's approval first, which it gave in the Finance Act 2015.[^act] In July 2015 they were repaid at £100. A year earlier their yield had put the price at about £61 by my calculation, so the last holders were paid well over half more than the stock had been worth. The right to repay at £100, which had capped the price in the 1880s, ended as a gift to the people still holding it.

## Then and Now: Long Gilts Fell Like the Consols of 1946

Five years after the last consols were gone, the long bonds that replaced them went through a fall of their own, from the same starting point as in 1946: a very low yield. A fund that holds British government bonds, or gilts, with 15 years or more to run shows it by the day:

{% capture code_gilts %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# the SPDR Bloomberg 15+ Year Gilt UCITS ETF, in pounds
toolkit = Toolkit(
    ["GLTL.L"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-02",
    end_date="2025-12-31",
    benchmark_ticker=None,
    convert_currency=False,
)

history = toolkit.get_historical_data(period="daily")
close_2025 = history["Close"]

# the first tab ends in 2024, the second runs to December 2025
close = close_2025.loc[:"2024-12-31"]

high = close.idxmax(), close.max()
low = close.idxmin(), close.min()
fall = close.min() / close.max() - 1
end_of_2024_against_high = close.iloc[-1] / close.max() - 1

low_to_2025 = close_2025.idxmin(), close_2025.min(), close_2025.min() / close_2025.max() - 1
end_of_2025 = close_2025.iloc[-1], close_2025.iloc[-1] / close_2025.max() - 1
```
{% endcapture %}
{% include ft-chart.html id="csl-gilts" src="/assets/data/article-charts.json" label="Daily closing price in pounds of the SPDR Bloomberg 15+ Year Gilt UCITS ETF, 2 January 2020 to 31 December 2024, and to 31 December 2025" code=code_gilts mcp="What was the daily closing price of the SPDR Bloomberg 15+ Year Gilt UCITS ETF (GLTL.L) from 2 January 2020 to 31 December 2025?" %}

**From its high in the first weeks of the pandemic, the fund lost more than half of its price in three and a half years.**

Inflation had returned, and the Bank of England raised its rate again and again. In the last days of September 2022 the selling of long gilts became so disorderly that the Bank stepped in to buy them for a while, to keep the problem from spreading through the financial system.[^boe] The price kept falling into 2023, and long gilts fell once more in 2025, when the fund set a new low early that September, about 60% below its high of March 2020. In December 2025 it closed the year at about £36, almost exactly where it had been at the low of October 2023.

The mechanism is the one of 1946. A government that borrows with consols gets the other side of the deal: it never has to find the money to repay. Money to repay is what Mexico lacked in 1994 [when its dollar-linked bills fell due within months](/articles/tequila-crisis-1994), With a consol, the whole cost of a rise in rates or prices lands on the lender.

For a professional, the lesson of the consol is to weigh the yield of any long bond against the inflation that could come, because the price alone may never win back a loss. The £100 paid back in 2015 bought only a few percent of what the same money had bought in 1946.

[^repaid]: [HM Treasury, repayment of £2.6 billion historical debt to be completed by government, 27 March 2015](https://www.gov.uk/government/news/repayment-of-26-billion-historical-debt-to-be-completed-by-government){:target="_blank"}
[^first]: [HM Treasury, Chancellor to repay part of our First World War debt, 31 October 2014](https://www.gov.uk/government/news/chancellor-osborne-to-repay-part-of-our-first-world-war-debt){:target="_blank"}
[^warloan]: [HM Treasury, Chancellor to repay the nation's First World War debt, 3 December 2014](https://www.gov.uk/government/news/chancellor-to-repay-the-nations-first-world-war-debt){:target="_blank"}
[^act]: [Finance Act 2015, explanatory notes to section 124](https://www.legislation.gov.uk/ukpga/2015/11/section/124/notes){:target="_blank"}
[^boe]: [Bank of England, Bank of England announces gilt market operation, 28 September 2022](https://www.bankofengland.co.uk/news/2022/september/bank-of-england-announces-gilt-market-operation){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly: the yield on consols and long-term government bonds from 1703 to 2015, Bank Rate as a calendar year average, the 10-year government bond yield and the consumer price index. The fund is the SPDR Bloomberg 15+ Year Gilt UCITS ETF (ticker GLTL on the London Stock Exchange), daily closing price in pounds from 2 January 2020 to 31 December 2024, and up to 31 December 2025 for the second tab of the last chart, via FinancialModelingPrep. The dates and amounts of the repayments are from the announcements of HM Treasury of 31 October 2014, 3 December 2014 and 27 March 2015, and the need for an Act from the explanatory notes to section 124 of the Finance Act 2015.

**How the series is built:** the yield is a yearly average. According to the dataset it is the yield on new long-term loans from 1703 to 1726, on the 3% perpetual annuities from 1727 to 1753 and on consols from 1756 to 2015. For 1888 to 1903 it uses Klovland's correction for the conversion of 1888.

**What I did to it:** the price of the 3% consols is 3 divided by the yield and that of the 2.5% consols is 2.5 divided by the yield, both per £100 nominal. I stopped the first in 1879 and started the second in 1903, so the years around the conversion, in which the yield is a corrected one, are left out. The value with interest adds £2.50 a year and buys consols with it at that year's average price. The real series are divided by the consumer price index, with 1946 at 100. The change per year is the standard deviation of the yearly change in each rate.

**Limits:** yearly averages hide the highs and lows within a year, so the lowest price of 1798 or 1974 was below the figures given here. The prices are calculated from yields and are not quotations. The value with interest leaves out income tax and dealing costs, and for most of these years the interest was taxed. The fund's closing price leaves out the interest it paid, as the price of a consol does. With that interest the fall from 9 March 2020 to 20 October 2023 was 54.4%. The price of about £61 for 2014 follows from a yearly average yield, and the stock was little traded by then.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jan Tore Klovland, "[Pitfalls in the Estimation of the Yield on British Consols, 1850-1914](https://ideas.repec.org/a/cup/jechis/v54y1994i01p164-187_01.html){:target="_blank"}" (Journal of Economic History, 1994), on the conversion of 1888 and what it does to the yield series. Martin Ellison and Andrew Scott, "[Managing the UK National Debt 1694-2018](https://www.aeaweb.org/articles?id=10.1257/mac.20180263){:target="_blank"}" (American Economic Journal: Macroeconomics, 2020), with the price of every British government bond since 1694. HM Treasury, "[Repayment of £2.6 billion historical debt to be completed by government](https://www.gov.uk/government/news/repayment-of-26-billion-historical-debt-to-be-completed-by-government){:target="_blank"}" (27 March 2015).

{% include ft-charts-script.html %}
