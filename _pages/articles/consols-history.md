---
title: "Consols History: 263 Years of Britain's Perpetual Bond"
date: 2030-12-31 15:00:00 +0100
last_modified_at: 2030-12-31
permalink: /articles/consols-history
excerpt: "Britain's consols paid interest from 1752 to 2015 without a date of repayment. Their yield stayed between 2.26% and 5.93% for 246 years, reached 15.17% in 1974, and the buyer of 1946 had lost 78% after inflation by then, interest included."
description: "The history of consols, Britain's perpetual bond, in data: a yield between 2.26% and 5.93% for 246 years, 15.17% in 1974, a real loss of 78% from 1946 to 1974 and repayment in 2015."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A bond that never has to be repaid is the purest bet on interest rates and prices there is. Britain's version paid out through 263 years of wars, a gold standard and one long inflation."
key_points:
  - "From 1715 to 1960 the yield on consols and the annuities before them stayed between 2.26% and 5.93%, with an average of 3.6% over those 246 years."
  - "The price of 2.5% consols fell 82.9% between 1946 and 1974, to about £16.50 for £100 nominal, and with all interest put back in the holder had still lost 78.2% after inflation."
  - "That holder was only ahead of inflation again in 1998, 52 years later, and the last consols were repaid at £100 on 5 July 2015."
cover:
  image: /assets/images/articles/consols-history/cover.jpg
  alt: "A crowded hall in the Bank of England in the nineteenth century, with clerks at a counter on the left and men and women in coats, shawls and bonnets waiting to collect the interest on their government stock."
  credit: "Dividend Day at the Bank of England, George Elgar Hicks (1824 to 1914), National Trust collection, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:George_Elgar_Hicks_(1824-1914)_-_Dividend_Day_at_the_Bank_of_England_-_207840_-_National_Trust.jpg"
  position: "50% 50%"
  creator: "George Elgar Hicks"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 5 July 2015 the British government repaid the last of its consols, £162.1 million of 2.5% Consolidated Stock, at £100 for every £100 nominal. The debt behind that stock was first issued in 1752, according to the [Treasury's announcement](https://www.gov.uk/government/news/repayment-of-26-billion-historical-debt-to-be-completed-by-government){:target="_blank"}, and in the 263 years in between it never had a date on which it had to be repaid.

What did it pay to lend to a government forever? For most of those years it paid a little over 3% and very little happened. From 1715 to 1960 the yield stayed between 2.26% and 5.93%. Inflation then moved it further than any war had. The yield reached 15.17% in 1974, and whoever had bought consols in 1946 had by then lost 78% after inflation, with all the interest counted. A consol matters beyond its own history because it is the simplest long bond there is: a fixed amount of interest and nothing else, so its price shows what a change in interest rates does to a promise that runs for decades. I use the yearly series of the Bank of England's millennium dataset from 1703 to 2015, and the daily price of a fund of long British government bonds from 2 January 2020 to 31 December 2024.

## The Yield Stayed Between 2.26% and 5.93% for 246 Years

A consol, short for consolidated annuity, paid a fixed interest on its nominal amount every year, and the government could repay it but never had to. Its yield is therefore the yearly interest divided by the price. The yield over three centuries, in which only the last part looks different:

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

**From 1715 to 1960 the yield was never below 2.26% and never above 5.93%, and it averaged 3.6% over those 246 years.** The low is that of 1897 and the high that of 1798, during the war with revolutionary France. Before 1715 the government had paid more. Its new long-term loans cost 8.7% in 1711 and 1712, during the War of the Spanish Succession.

After 1960 the series leaves that band. The yield was above 6% in every year from 1964 to 1997 and at 10% or more in 14 years, with a high of 15.17% in 1974. So a lender to the British state saw a larger change in yield between 1960 and 1974 than in the two and a half centuries before.

## A War With France Took the Price From £90 to £51

The yield of a consol moved because its price moved, since the interest was fixed at £3 a year for every £100 nominal. Turning the yield around gives the price, and the price shows the wars better than the yield does:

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

**The price of £100 nominal averaged £90.1 in 1792, the last year of peace, and £50.6 in 1798, a fall of 43.8% in six years.** The American War of Independence had done much the same, from £88.8 in 1775 to £56.7 in 1784. In both wars the government borrowed more every year and buyers asked a lower price for each new loan.

The low price had a cost that outlasted the war. A government that sells 3% consols at £50.6 adds about £198 to its nominal debt for every £100 it receives. That is a simplification, because the loans of those years came in several forms, but it is the reason why the debt that Britain carried after 1815 was so large on paper.

After the wars the price climbed back, to £93.5 in 1824 and £99.0 in 1852, and there it met a ceiling. The government was allowed to repay consols at £100, so nobody would pay much more than that. When the price did pass £100 in the 1880s, the chancellor George Goschen used that right. His conversion of 1888 replaced the 3% consols with a stock that paid 2.75% and from 1903 paid 2.5%, the 2.5% Consolidated Stock that lasted until 2015. The holder of a consol therefore carried the losses of a rise in interest rates in full, while the gain from a fall was capped by the borrower.

## Bank Rate Moved Eight Times as Much as the Consol Yield

Next to this long yield stood a short one. Bank Rate was the rate at which the Bank of England lent to the money market for weeks or months. Under the gold standard the two behaved very differently:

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

**Between 1822 and 1913 the yearly average of Bank Rate ranged from 2.0% to 7.35%, while the consol yield stayed between 2.26% and 3.81%.** From one year to the next Bank Rate changed by 1.09 percentage points, measured as a standard deviation, and the consol yield by 0.13 points, an eighth of that. In 1864 Bank Rate averaged 7.35% and consols yielded 3.35%.

The long yield is roughly the short rate that lenders expect on average over a very long time, so the chart says what they expected. A Bank Rate of 7% was seen as something that would pass within months, because the pound was tied to gold and the Bank raised its rate to protect its gold reserve and lowered it once the gold came back. That is my reading of the two lines. The data shows how little the long yield reacted, and the reason is not in it.

It also shows that a long loan was no dearer than a short one. Bank Rate was above the consol yield in 73 of those 92 years. The opposite extreme came at the very end. From 2009 to 2014 Bank Rate averaged 0.5% and consols yielded 3.7 percentage points more on average. The 4.14 points of 2010 are the widest gap of the 260 years.

## The Buyer of 1946 Had Lost 78% After Inflation by 1974

In 1946 the yield was 2.59%, the lowest since 1900. At a yield that low the price of a perpetual bond is at its most sensitive. One percentage point more, from 2.59% to 3.59%, takes 27.9% off the price. At a yield of 15.17% the same step costs 6.2%. The price of the 2.5% consols, and on the second tab what a holder had left after inflation:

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

**Between 1946 and 1974 the price fell 82.9%, from £96.5 to £16.5, and with every interest payment put back into consols the holder had 78.2% less buying power than at the start.** Consumer prices rose 4.1 times in those 28 years. The price alone, after inflation, stood at 4.2 with 1946 at 100.

The interest is what made the difference in the end. In money the holder who kept buying consols with it was down only 10.5% in 1974, and at a yield of 15% every pound of interest bought almost six times as much stock as in 1946. From there the value with interest rose, and in 1998 it passed its buying power of 1946 for the first time, 52 years after the start. In 2014 it stood at 242.

Set against the wars, this is the larger loss, and it came in peacetime. Between 1903 and 1920 the same stock fell 48.0% in price, about as much as the 3% consols in the 1790s. Those falls came with a war that everybody could see, and the price came back afterwards. The fall of 1946 to 1974 came from a rise in prices that the yield of 2.59% had left no room for.

## The 10-Year Yield Fell to 2.62% and the Last Consols Were Repaid

By the 1990s consols were a small leftover of the debt, and the government borrowed with bonds that had a date. What ended the consols was the fall in the yield on those bonds:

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

**The 10-year yield averaged 2.62% in 2014 and had been below 4% in every year since 2009.** With that, the government could borrow for less than it paid on its oldest loans. On 31 October 2014 the Treasury [announced](https://www.gov.uk/government/news/chancellor-osborne-to-repay-part-of-our-first-world-war-debt){:target="_blank"} that it would repay £218 million of 4% Consols, first issued by Winston Churchill in 1927, on 1 February 2015. It called this the first repayment of such a bond in 67 years. The [3.5% War Loan](https://www.gov.uk/government/news/chancellor-to-repay-the-nations-first-world-war-debt){:target="_blank"} followed on 9 March 2015, with £1.9 billion and more than 120,000 holders.

The 2.5% consols came last, and for them the sum is different. Parliament had to give its approval first, which it did in the Finance Act 2015. On 5 July 2015 the stock was repaid at £100 together with three other old loans, £382 million in total, which brought the old loans repaid since the first announcement to £2.6 billion. The consol yield of 2014 averaged 4.07%, which puts the price at about £61 by my calculation. A holder who was paid £100 therefore received well over half more than the stock had been worth a year earlier, and the borrower's right to repay at £100, which had capped the price in the 1880s, ended as a gift to the last holders.

## Then and Now: Long Gilts Lost 57% Between 2020 and 2023

Five years after the last consols were gone, the long bonds that replaced them went through a fall of their own. The starting point was the same as in 1946, a very low yield. A fund that holds British government bonds, or gilts, with 15 years or more to run shows it by the day:

{% capture code_gilts %}
```python
# pip install financetoolkit
from financetoolkit import Toolkit

# the SPDR Bloomberg 15+ Year Gilt UCITS ETF, in pounds
toolkit = Toolkit(
    ["GLTL.L"],
    api_key="FINANCIAL_MODELING_PREP_KEY",
    start_date="2020-01-02",
    end_date="2024-12-31",
    benchmark_ticker=None,
    convert_currency=False,
)

history = toolkit.get_historical_data(period="daily")
close = history["Close"]

high = close.idxmax(), close.max()
low = close.idxmin(), close.min()
fall = close.min() / close.max() - 1
end_of_2024_against_high = close.iloc[-1] / close.max() - 1
```
{% endcapture %}
{% include ft-chart.html id="csl-gilts" src="/assets/data/article-charts.json" label="Daily closing price in pounds of the SPDR Bloomberg 15+ Year Gilt UCITS ETF, 2 January 2020 to 31 December 2024" code=code_gilts mcp="What was the daily closing price of the SPDR Bloomberg 15+ Year Gilt UCITS ETF (GLTL.L) from 2 January 2020 to 31 December 2024?" %}

**The fund closed at £83.66 on 9 March 2020 and at £36.10 on 20 October 2023, a fall of 56.8% in 1,320 days.** It had already been at £36.60 on 27 September 2022, and it ended 2024 at £36.69, which is 56.1% below the high. Consols needed from 1946 to 1961 to lose that much of their price.

The mechanism is that of the consols of 1946. The lower the yield at the start, the more of the price a rise of one percentage point takes away, and a bond without an end date or with decades to run has nothing else to fall back on. A government that borrows this way gets the other side of it. It never has to find the money to repay, which is what Mexico lacked in 1994 [when its dollar-linked bills fell due within months](/articles/tequila-crisis-1994), and the whole cost of a rise in rates or prices lands on the lender.

For a professional the consol leaves two things to watch in any long bond. The first is the yield against the inflation that could come. A yield of 2.59% in 1946 only worked out if prices stood still, as they had for the holders of the nineteenth century, and they did not. The second is the time it takes to earn a loss back. The price of 1946 never returned while the stock was traded. What brought the holder back after 52 years was the interest, put back in at 10% and more. A buyer who spent the interest never recovered in buying power, and the repayment at £100 in 2015 was worth about 4% of what £96.5 had bought in 1946.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data for the UK](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1), yearly: the yield on consols and long-term government bonds from 1703 to 2015, Bank Rate as a calendar year average, the 10-year government bond yield and the consumer price index. The fund is the SPDR Bloomberg 15+ Year Gilt UCITS ETF (ticker GLTL on the London Stock Exchange), daily closing price in pounds from 2 January 2020 to 31 December 2024, via FinancialModelingPrep. The dates and amounts of the repayments are from the announcements of HM Treasury of 31 October 2014, 3 December 2014 and 27 March 2015, and the need for an Act from the [explanatory notes](https://www.legislation.gov.uk/ukpga/2015/11/section/124/notes){:target="_blank"} to section 124 of the Finance Act 2015.

**How the series is built:** the yield is a yearly average. According to the dataset it is the yield on new long-term loans from 1703 to 1726, on the 3% perpetual annuities from 1727 to 1753 and on consols from 1756 to 2015. For 1888 to 1903 it uses Klovland's correction for the conversion of 1888.

**What I did to it:** the price of the 3% consols is 3 divided by the yield and that of the 2.5% consols is 2.5 divided by the yield, both per £100 nominal. I stopped the first in 1879 and started the second in 1903, so the years around the conversion, in which the yield is a corrected one, are left out. The value with interest adds £2.50 a year and buys consols with it at that year's average price. The real series are divided by the consumer price index, with 1946 at 100. The change per year is the standard deviation of the yearly change in each rate.

**Limits:** yearly averages hide the highs and lows within a year, so the lowest price of 1798 or 1974 was below the figures given here. The prices are calculated from yields and are not quotations. The value with interest leaves out income tax and dealing costs, and for most of these years the interest was taxed. The fund's closing price leaves out the interest it paid, as the price of a consol does. With that interest the fall from 9 March 2020 to 20 October 2023 was 54.4%. The price of about £61 for 2014 follows from a yearly average yield, and the stock was little traded by then.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads the dataset directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jan Tore Klovland, "[Pitfalls in the Estimation of the Yield on British Consols, 1850-1914](https://ideas.repec.org/a/cup/jechis/v54y1994i01p164-187_01.html){:target="_blank"}" (Journal of Economic History, 1994), on the conversion of 1888 and what it does to the yield series. Martin Ellison and Andrew Scott, "[Managing the UK National Debt 1694-2018](https://www.aeaweb.org/articles?id=10.1257/mac.20180263){:target="_blank"}" (American Economic Journal: Macroeconomics, 2020), with the price of every British government bond since 1694. HM Treasury, "[Repayment of £2.6 billion historical debt to be completed by government](https://www.gov.uk/government/news/repayment-of-26-billion-historical-debt-to-be-completed-by-government){:target="_blank"}" (27 March 2015).

{% include ft-charts-script.html %}
