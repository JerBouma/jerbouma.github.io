---
title: "The Panic of 1907 Explained: Output Fell 12.6% in One Year"
seo_title: "The Panic of 1907 Explained: Causes, Trust Companies and Cost"
date: 2028-10-10 15:00:00 +0200
last_modified_at: 2028-10-10
permalink: /articles/panic-of-1907
excerpt: "A failed corner in a copper share set off a run on New York's trust companies in October 1907. Output per person fell 12.6% the year after, although two thirds of the 37.7% fall in share prices had come before the run began."
description: "The Panic of 1907 explained with data: a failed copper corner, a run on the trust companies, shares down 37.7% and US output per person 12.6% lower in 1908."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A failed corner in one copper share closed a trust company in New York within a week. Money had been getting dearer for a year by then, and the bill came the year after."
key_points:
  - "The Knickerbocker Trust Company suspended on 22 October 1907. The S&P Composite fell 10.9% that month, its largest monthly fall between 1871 and 1913, and stood 37.7% below September 1906 in November."
  - "Two thirds of that fall came before the run: in September 1907 the index was already 25.7% lower, after a year in which the American short-term rate averaged 7.0%."
  - "Output per person in the United States was 12.6% lower in 1908 than in 1907. In 1914, when no American banking crisis is recorded, it still fell 9.4%."
cover:
  image: /assets/images/articles/panic-of-1907/cover.jpg
  alt: "Men in bowler hats and two women in long skirts and large hats at the entrance of the Knickerbocker Trust Company in New York, between two fluted stone columns, on the day it reopened in March 1908."
  credit: "Opening Knickerbocker Trust, 26 March 1908, Bain News Service, Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Opening_Knickerbocker_Trust_LCCN2014680239.jpg"
  position: "50% 45%"
  creator: "Bain News Service"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 22 October 1907 the Knickerbocker Trust Company in New York suspended payments after its depositors had withdrawn nearly $8 million. Six days earlier two speculators had failed to corner the shares of a copper mining company, and the president of the Knickerbocker was known to do business with one of them.

How could one failed speculation do so much damage? It hit a market that had been short of money for a year, and it hit the part of the banking system that held the least cash. American share prices were already 25.7% below their high when the run began and 37.7% below it a month later, and output per person fell 12.6% in 1908, more than in any other year between 1871 and 1931. A panic of a few weeks can cost more than a long fall in prices, and that is the reason to look at it closely. I use Robert Shiller's monthly data on American shares from 1905 to 1909 and the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} for interest rates, banking crises, money and output from 1850 to 1931.

## Two Thirds of the Fall in Shares Came Before the Run

The account of the panic that I follow is the one Jon Moen and Ellis Tallman wrote for the Federal Reserve's [history of the panic](https://www.federalreservehistory.org/essays/panic-of-1907){:target="_blank"}. On 16 October 1907 F. Augustus Heinze and Charles Morse failed in their attempt to corner United Copper. On Friday 18 October it became known that Charles Barney, the president of the Knickerbocker Trust, was an associate of Morse, and depositors started to queue. The following Monday the bank that cleared the Knickerbocker's cheques said that it would stop doing so. On Tuesday the trust closed its doors.

The stock exchange felt it the same day. Brokers borrowed overnight to carry their shares, and the rate on those loans went from 9.5% to 70% on 22 October and to 100% two days later. The S&P Composite, an index of the shares listed in New York, puts those weeks at the end of a much longer fall:

{% capture code_stocks %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="1913-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

# the price, the earnings and the dividends with September 1906 = 100
data = pd.DataFrame(
    {
        "Price": shiller["Price"] / shiller["Price"].loc["1906-09"] * 100,
        "Earnings": shiller["Earnings"] / shiller["Earnings"].loc["1906-09"] * 100,
        "Dividends": shiller["Dividend"] / shiller["Dividend"].loc["1906-09"] * 100,
    }
).loc["1905-01":"1909-12"]

fall_before_the_run = data["Price"].loc["1907-09"] / 100 - 1
fall_to_november_1907 = data["Price"].loc["1907-11"] / 100 - 1
share_before_the_run = fall_before_the_run / fall_to_november_1907
back_at_september_1906 = data["Price"].loc["1907-11":].ge(100).idxmax()

# the largest monthly falls between 1871 and 1913
monthly_changes = shiller["Price"].pct_change().loc["1871-02":"1913-12"]
largest_falls = monthly_changes.nsmallest(3)

# earnings and dividends
earnings_fall = shiller["Earnings"].loc["1908-12"] / shiller["Earnings"].loc["1906-12"] - 1
dividends_fall = shiller["Dividend"].loc["1908-12"] / shiller["Dividend"].loc["1907-12"] - 1
```
{% endcapture %}
{% include ft-chart.html id="p07-stocks" src="/assets/data/article-charts.json" label="The price, earnings and dividends of the S&P Composite, monthly, January 1905 to December 1909, with September 1906 at 100" code=code_stocks mcp="What were the price, the earnings and the dividend of the S&P Composite in each month from January 1905 to December 1909 according to Robert Shiller's US stock market data?" %}

**In September 1907, the month before the run, share prices were already 25.7% below their level of September 1906, which is two thirds of the 37.7% they had lost by November.** There had been a first break in March 1907, when the index fell 9.8% in a month. October's fall of 10.9% is the largest of any month between 1871 and 1913, and March 1907 is the second largest.

The second tab shows why I would not call this a bubble that burst. The earnings of the companies in the index rose until the end of 1906 and were 23.7% lower two years later, and their dividends fell 9.1% in 1908. Share prices started falling while profits were still rising. They passed the level of September 1906 again in August 1909.

## Money Was Dearer Than in Any Year Since 1873

What changed in the autumn of 1906 was the price of money, and it changed in London first. In April 1906 an earthquake and fire destroyed much of San Francisco, and a good part of the damage was insured abroad. Kerry Odell and Marc Weidenmier [showed](https://doi.org/10.1017/S0022050704043062){:target="_blank"} that foreign insurers paid their claims out of funds at home, so that large amounts of gold flowed to the United States that autumn. The Bank of England was losing that gold and answered as it always did. It raised Bank Rate from 4% to 6% between 11 and 19 October 1906 and discriminated against American bills in the London market. Short-term rates in three countries, with the yields on government bonds on the second tab:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="1913-12-31")

countries = ["United States", "United Kingdom", "Germany"]

short_term = economics.get_short_term_interest_rate(countries=countries, period="yearly")
short_term.index = short_term.index.astype(str)
long_term = economics.get_long_term_interest_rate(countries=countries, period="yearly")
long_term.index = long_term.index.astype(str)

# the year with the highest American short-term rate after 1873
highest_year = short_term["United States"].loc["1874":"1913"].idxmax()

# the change in the long-term rate between 1905 and 1907
long_term_change = long_term.loc["1907"] - long_term.loc["1905"]

data = short_term.loc["1900":"1913"]
```
{% endcapture %}
{% include ft-chart.html id="p07-rates" src="/assets/data/article-charts.json" label="Short-term interest rates and long-term government bond yields in the United States, the United Kingdom and Germany, yearly, 1900 to 1913" code=code_rates mcp="What were the yearly short-term interest rate and the long-term interest rate of the United States, the United Kingdom and Germany from 1900 to 1913 according to the Global Macro Database?" %}

**The American short-term rate averaged 7.0% over 1907, against 1.8% in 1904, and that is the highest yearly average between 1874 and 1913.** The British rate averaged 4.9% and the German rate 5.1%, and both are the highest of those forty years as well. A country that borrows short in another country's market pays for it when that market turns away, as [Mexico found in the Tequila crisis of 1994](/articles/tequila-crisis-1994).

Bond yields moved far less. The American long-term rate rose from 3.43% in 1905 to 3.85% in 1907, which is 42 basis points, and the British one by 19 basis points. The strain was in money for a few days or months, the kind that brokers and trust companies lived on. When the run came the Bank of England raised its rate three more times in eight days, to 7% on 7 November 1907. It had last been that high in 1873.

## Eight Countries Had a Banking Crisis in 1907

With money dear everywhere, New York was one of several places where banks failed. The Global Macro Database marks a year as a banking crisis for a country when the research behind it dates runs, failures or rescues across the banking system in that year. Counted by year:

{% capture code_crises %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1850-01-01", end_date="1914-12-31")

crises = economics.get_banking_crisis()
crises.index = crises.index.astype(str)

# the number of countries marked in each year
countries_in_crisis = crises.sum(axis=1).loc["1850":"1913"]

# the countries of 1907 and of 1914
countries_1907 = list(crises.columns[crises.loc["1907"] > 0])
countries_1914 = list(crises.columns[crises.loc["1914"] > 0])
```
{% endcapture %}
{% include ft-chart.html id="p07-crises" src="/assets/data/article-charts.json" label="The number of countries with a banking crisis in each year from 1850 to 1913" code=code_crises mcp="Which countries had a banking crisis in each year from 1850 to 1913 according to the Global Macro Database, and how many were there in 1907?" %}

**Eight countries are marked in 1907: the United States, Italy, Japan, Sweden, Denmark, the Netherlands, Egypt and Chile.** Only 1890, the year of the Baring crisis, has as many between 1850 and 1913, and no other year has more than five. Moen and Tallman call 1907 the first worldwide financial crisis of the twentieth century.

In New York the weak part was the trust companies. They took deposits like banks, but most of them were not members of the New York Clearing House, the association through which the banks of the city lent to each other in a panic. They kept about 5% of their deposits in cash, where national banks kept 25%. When the Knickerbocker asked for help, the Clearing House refused because it was not a member, and J.P. Morgan refused because nobody could tell him in time whether it was solvent.

After it closed, the run moved to the Trust Company of America and went on for two weeks. This time Morgan collected cash from banks and large companies and had it lent where it was needed, including to the brokers on the stock exchange. On 26 October the banks of the Clearing House restricted the payment of deposits in cash. The trust companies never did, and they lost over 36% of their deposits between 22 August and 19 December 1907, while the deposits of the national banks in the city rose.

## Output Per Person Fell 12.6% in 1908

The panic was over by the end of the year, and its cost came after that. Real GDP per person, which is what a country produces in a year after inflation and divided by its population, in four countries against its level of 1907:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="1931-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita()
per_person.index = per_person.index.astype(str)
per_person = per_person[["United States", "Canada", "United Kingdom", "Germany"]]

# real GDP per person with 1907 = 100
data = (per_person / per_person.loc["1907"] * 100).loc["1900":"1913"]

# the largest yearly falls in the United States between 1871 and 1931
largest_falls = per_person["United States"].pct_change().loc["1871":"1931"].nsmallest(3)

# the two years after 1873 and after 1892
change_1873_to_1875 = per_person["United States"].loc["1875"] / per_person["United States"].loc["1873"] - 1
change_1892_to_1894 = per_person["United States"].loc["1894"] / per_person["United States"].loc["1892"] - 1

# cash (M0) and deposits (M2 less M0) in the United States
money = economics.get_money_supply(countries=["United States"])
money.columns = [column[0] for column in money.columns]
money.index = money.index.astype(str)
money["Deposits"] = money["M2"] - money["M0"]
change_1907_to_1908 = money[["M0", "Deposits"]].loc["1908"] / money[["M0", "Deposits"]].loc["1907"] - 1

unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="p07-output" src="/assets/data/article-charts.json" label="Real GDP per person in the United States, Canada, the United Kingdom and Germany, and cash and deposits in the United States, yearly, 1900 to 1913, with 1907 at 100" code=code_output mcp="What was real GDP per capita in the United States, Canada, the United Kingdom and Germany in each year from 1900 to 1913 according to the Global Macro Database, rebased to 100 in 1907?" %}

**Output per person in the United States was 12.6% lower in 1908 than in 1907, the largest fall in one year between 1871 and 1931.** The two years after the panic of 1873 cost 3.4% and the two years after 1892 cost 14.3%. Unemployment went from 2.8% to 8.0%. Canada lost 7.9% and the United Kingdom 4.9%, while Germany, which has no crisis mark in 1907, grew 3.4%.

The second tab has the mechanism. Cash in the United States grew 8.6% between 1907 and 1908 and deposits fell 3.2%. People and banks held on to notes and coin, and a bank that is hoarding cash calls in loans and makes no new ones. That is my reading of how six weeks in New York reached factories in the rest of the country. The data shows the two moving together and can't prove that one caused the other, and the year of dear money before the panic will have done part of the damage.

The recovery is harder to read. Output per person rose 5.0% in 1909 and was still 3.0% below the level of 1907 in 1913. Moen and Tallman write that the real economy recovered in little over a year, and other estimates of output for these years fall less and come back sooner than this one.

## Then and Now: In 1914 the Banks Held and Output Still Fell

Seven years later the system was tested again, and harder. When war broke out in Europe in the summer of 1914, it set off a financial panic and an outflow of gold from the United States, and the New York Stock Exchange did not open on 31 July. The Federal Reserve Act had been signed the previous December, but the Reserve Banks only [opened on 16 November](https://www.federalreservehistory.org/essays/feds-formative-years){:target="_blank"}. What the banks did have was a law passed after 1907. The Aldrich-Vreeland Act of 1908 let them issue emergency currency in a panic, and the clearing houses issued their loan certificates as they had in 1907. Deposits and output in the years around both episodes:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01", end_date="1916-12-31")

money = economics.get_money_supply(countries=["United States"])
money.columns = [column[0] for column in money.columns]
money.index = money.index.astype(str)
deposits = money["M2"] - money["M0"]

per_person = economics.get_real_gross_domestic_product_per_capita()
per_person.index = per_person.index.astype(str)
output = per_person["United States"]


def years_from(series: pd.Series, year: int) -> pd.Series:
    """The series from two years before a year to three years after it, with that year at 100."""
    window = series.loc[str(year - 2) : str(year + 3)]
    return (window / series.loc[str(year)] * 100).set_axis(range(-2, 4))


deposits_by_year = pd.DataFrame({"1907": years_from(deposits, 1907), "1913": years_from(deposits, 1913)})
output_by_year = pd.DataFrame({"1907": years_from(output, 1907), "1913": years_from(output, 1913)})

# the countries with a banking crisis in 1914
crises = economics.get_banking_crisis()
crises.index = crises.index.astype(str)
countries_1914 = list(crises.columns[crises.loc["1914"] > 0])

unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly")
```
{% endcapture %}
{% include ft-chart.html id="p07-1914" src="/assets/data/article-charts.json" label="Deposits and real GDP per person in the United States by years from 1907 and from 1913, with those years at 100" code=code_then_now mcp="What were the M0 and M2 money supply and real GDP per capita of the United States in each year from 1905 to 1916 according to the Global Macro Database?" %}

**The database marks 14 countries with a banking crisis in 1914, the United Kingdom, Germany and France among them, and the United States is not one of them.** American deposits grew 4.2% between 1913 and 1914, where they had fallen 3.2% after 1907. Margaret Jacobson and Ellis Tallman [describe 1914](https://www.clevelandfed.org/publications/working-paper/2013/wp-1304-liquidity-provision-during-the-crisis-of-1914-private-and-public-sources){:target="_blank"} as a banking panic that was avoided, and they give the credit to temporary credit that reached a wide range of financial firms.

The second tab is less comfortable. Output per person fell 9.4% in 1914 and unemployment rose from 4.3% to 7.9%, about where it had been in 1908. Keeping the banks open did not keep the economy going. The outbreak of a war in Europe was a shock of its own, and emergency currency does nothing about that.

So I would be careful with the lesson usually drawn from 1907, that a lender in a panic would have prevented the slump. The two episodes show that such a lender protects deposits. For the rest I would watch what came before the panic in both cases: the short-term rate, which had almost quadrupled in three years by 1907, and how much of the system's deposits sit with firms that have no claim on help. The comparison rests on two years of estimated output, and a revision of a few percent in 1908 or 1914 would change how close the two falls are. It would not turn either year into growth.


### Data and method

**Source:** the American share prices, earnings and dividends are from Robert Shiller's [US stock market data](https://shillerdata.com/){:target="_blank"}, monthly from January 1871 to December 1913. Short-term and long-term interest rates, banking crisis years, money supply, unemployment and real GDP per person are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), yearly from 1850 to 1931.

**How the series is built:** for these years the S&P Composite is the index that the Cowles Commission built in the 1930s from the shares listed in New York. Each value is the average of a month, and earnings and dividends are yearly figures spread over the months. The Global Macro Database joins historical and official sources into one yearly series per country. Its banking crisis years come from the crisis lists of earlier researchers.

**What I did to it:** I set share prices, earnings and dividends to 100 in September 1906, the highest month before the fall, and output per person, cash and deposits to 100 in 1907. Cash is M0 and deposits are M2 less M0. For the comparison with 1914 I counted the years from 1907 and from 1913 and set both to 100. The crisis count is the number of countries marked in a year.

**Limits:** monthly averages hide the worst days of October 1907, and yearly averages hide a Bank Rate of 7%. The dates of the corner, the run and the restriction of cash payments, the overnight rates, the cash reserves of the trust companies and their loss of deposits are from Moen and Tallman's essay and are not in the datasets. The dates and levels of Bank Rate are from the Bank of England's [list of changes in Bank Rate since 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xls){:target="_blank"}. Output of these years is an estimate made long afterwards, and reconstructions differ by several percentage points for 1908.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jon Moen and Ellis Tallman, "[The Bank Panic of 1907: The Role of Trust Companies](https://doi.org/10.1017/S0022050700011414){:target="_blank"}" (Journal of Economic History, 1992), which finds that the contraction of loans and deposits in New York was confined to the trust companies. Kerry Odell and Marc Weidenmier, "[Real Shock, Monetary Aftershock: The 1906 San Francisco Earthquake and the Panic of 1907](https://doi.org/10.1017/S0022050704043062){:target="_blank"}" (Journal of Economic History, 2004), for the gold flows of 1906 and the Bank of England's response. Margaret Jacobson and Ellis Tallman, "[Liquidity Provision during the Crisis of 1914: Private and Public Sources](https://www.clevelandfed.org/publications/working-paper/2013/wp-1304-liquidity-provision-during-the-crisis-of-1914-private-and-public-sources){:target="_blank"}" (Federal Reserve Bank of Cleveland, 2013), on the emergency currency and the clearing house certificates of 1914.

{% include ft-charts-script.html %}
