---
title: "The Panic of 1907 Explained: Output Fell 12.6% in One Year"
seo_title: "The Panic of 1907 Explained: Causes, Trust Companies and Cost"
date: 2032-10-12 15:00:00 +0200
last_modified_at: 2030-07-30
permalink: /articles/panic-of-1907
excerpt: "In October 1907 a failed gamble on a copper share set off a run on the trust companies of New York, in a country without a central bank, and the bill came the year after."
description: "The Panic of 1907 explained with data: a failed copper corner, a run on the trust companies, shares down 37.7% and US output per person 12.6% lower in 1908."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the autumn of 1907 New York had no central bank. When depositors lined up outside a trust company, it fell to the other banks and one private banker to decide who would be saved."
cover:
  image: /assets/images/articles/panic-of-1907/cover.jpg
  alt: "Men in bowler hats and two women in long skirts and large hats at the entrance of the Knickerbocker Trust Company in New York, between two fluted stone columns, on the day it reopened in March 1908."
  credit: "Opening Knickerbocker Trust, 26 March 1908, Bain News Service, Library of Congress, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Opening_Knickerbocker_Trust_LCCN2014680239.jpg"
  position: "50% 45%"
  creator: "Bain News Service"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In 1907 the United States had the largest economy in the world, and it had no central bank. When a bank in New York ran short of cash, it could turn to the other banks of the city or to a wealthy private banker, and if neither would help, it closed. For most of that decade this hardly seemed to matter. Then, in October, a gamble on the shares of a copper company went wrong, and within a week a large trust company in New York had shut its doors. This is the story of how a failed speculation turned into a national panic, and of why the damage only showed the year after.

## A Failed Corner Started a Run

In the middle of October two speculators, F. Augustus Heinze and Charles Morse, tried to corner the shares of United Copper: to buy up so many of them that anyone who had sold the shares short, betting on a fall with borrowed shares, would have to buy from the two men at any price. The attempt failed, and depositors grew nervous about every bank the two men were connected to. Charles Barney, the president of the Knickerbocker Trust Company, was known to do business with Morse. When that came out, depositors started to queue for their money, and the bank that cleared the Knickerbocker's cheques said it would stop doing so. On 22 October 1907, after depositors had taken out nearly $8 million, the trust closed.

The stock exchange felt it at once. Brokers borrowed from day to day to carry their shares, and within days the rate on those loans went as high as 100% a year. The S&P Composite, the index of the shares listed in New York, from 1905 to 1909:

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

**By the time the first depositors queued, share prices had already lost about a quarter of their value.**

October 1907 was still the worst month for shares in the four decades of data before the First World War. But the slide had started a year earlier, in the autumn of 1906, and there had been a sharp break in March 1907. The second tab shows that the profits of the companies in the index kept rising until the end of 1906, so prices started falling while business was still good. I would not call that a bubble that burst. Something else was squeezing the market, and it had to do with the price of money.

## An Earthquake Drained London's Gold

In April 1906 an earthquake and the fires after it destroyed much of San Francisco. A good part of the damage was insured in Britain, and the British insurers paid their claims by sending gold to America that autumn.[^odell] The Bank of England, which guarded Britain's gold reserve, did what it always did when gold left the country. It raised its rate twice in October 1906, and it made it harder for American borrowers to sell their bills, the short-term IOUs of trade and finance, in London. Money soon got dearer on both sides of the Atlantic, and in Germany as well:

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

**In 1907 short-term money in New York cost more than in any year since the panic of 1873.**

That earlier panic had begun with the failure of the banking house Jay Cooke & Company and was followed by years of depression. Rates in London and Berlin were also the highest in forty years. Bond yields barely moved, which shows where the strain was: in money lent for days or months, the kind that brokers and trust companies lived on. A country that borrows short in another country's market pays for it when that market turns away, as [Mexico found in the Tequila crisis of 1994](/articles/tequila-crisis-1994). When the run in New York came, the Bank of England raised its rate three more times in little more than a week, to 7%, a level it had last set in 1873.[^boe]

## Banks Failed From Italy to Chile

New York was not the only place where banks got into trouble that year. The Global Macro Database marks a year as a banking crisis for a country when the research behind it finds runs on banks, failures or rescues across that country's banking system in that year. Counted by year:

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

**Of all the years since 1850, only 1890, when the London bank Barings nearly collapsed over its loans in Argentina, had seen as many countries in a banking crisis at once.**

The list for 1907 runs from Italy, Sweden and the Netherlands to Japan, Egypt and Chile, and Jon Moen and Ellis Tallman, who wrote the Federal Reserve's history of the panic, call it the first worldwide financial crisis of the twentieth century. With money dear in every financial centre, a bank that lived on short-term funds was exposed wherever it stood.

## The Trust Companies Had Nobody to Turn To

In New York the weak spot was the trust companies. They took deposits much like banks did, but they kept far less cash in the vault, about a twentieth of their deposits against a quarter at the national banks.[^fedessay] Most of them were also not members of the New York Clearing House, the association through which the banks of the city helped each other in a panic. When the Knickerbocker asked for help, the Clearing House turned it away because it was not a member. J.P. Morgan, the most powerful banker in the country, refused as well, because nobody could tell him in time whether the trust was solvent.

After the Knickerbocker closed, the run moved on to the Trust Company of America and went on for two weeks. This time Morgan stepped in. He collected cash from banks and large companies and had it lent where it was needed, including to the brokers on the stock exchange. Late in October the banks of the Clearing House also limited how much cash their depositors could take out, which slowed the run but meant that for a time people could not get all of their own money in cash.

**The run stopped, but by December the trust companies had lost more than a third of their deposits, while the deposits of the national banks in the city grew.**

## Factories Paid the Bill in 1908

By the end of the year the panic was over, but the cost was still to come. Real GDP per person is what a country produces in a year, adjusted for inflation and divided by its population. In four countries, with the level of 1907 set to 100:

{% capture code_output %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1870-01-01", end_date="2025-12-31")

per_person = economics.get_real_gross_domestic_product_per_capita()
per_person.index = per_person.index.astype(str)
per_person = per_person[["United States", "Canada", "United Kingdom", "Germany"]]

# real GDP per person with 1907 = 100
data = (per_person / per_person.loc["1907"] * 100).loc["1900":"1913"]

# the largest yearly falls in the United States between 1871 and 1931
largest_falls = per_person["United States"].pct_change().loc["1871":"1931"].nsmallest(3)

# the third tab: American output per person up to 2025, with 1907 = 100
since_1900 = (per_person["United States"] / per_person["United States"].loc["1907"] * 100).loc["1900":"2025"]
largest_falls_since = per_person["United States"].pct_change().loc["1909":"2025"].nsmallest(3)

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
{% include ft-chart.html id="p07-output" src="/assets/data/article-charts.json" label="Real GDP per person in the United States, Canada, the United Kingdom and Germany, and cash and deposits in the United States, yearly, 1900 to 1913, with 1907 at 100, and American real GDP per person up to 2025" code=code_output mcp="What was real GDP per capita in the United States, Canada, the United Kingdom and Germany in each year from 1900 to 2025 according to the Global Macro Database, rebased to 100 in 1907?" %}

**In 1908 Americans produced about an eighth less per person than the year before, the largest fall in any year between 1871 and the Great Depression.**

Unemployment almost tripled. Canada and Britain also had a bad year, while Germany, which had no banking crisis in 1907, kept growing. The second tab shows what I think is the mechanism. People and banks held on to notes and coin, so cash in the United States went up while deposits went down, and a bank that is hoarding cash calls in loans and makes no new ones. That is my reading of how a few weeks in New York reached factories in the rest of the country. The data shows the two moving together and can't prove that one caused the other, and the year of dear money before the panic will have done part of the damage.

The recovery is harder to read. In this data, output per person in 1913 was still a little below its level of 1907. Moen and Tallman, however, write that the real economy recovered in little over a year, and other estimates of output for these years fall less and come back sooner. The third tab follows American output per person up to 2025. Since 1908, output per person has fallen further in only one year, 1932, the worst year of the Great Depression. In 2025 Americans produced about nine times as much per person as they had in 1907.

## Then and Now: In 1914 the Banks Held and Output Still Fell

Seven years later the system was tested again. When war broke out in Europe in the summer of 1914, it set off a financial panic and an outflow of gold from the United States, and the New York Stock Exchange did not open on 31 July. Congress had passed the Federal Reserve Act the previous December, but the new Reserve Banks only opened in November.[^formative] What the banks did have was a law passed after 1907. The Aldrich-Vreeland Act of 1908 let them issue emergency currency in a panic, and the clearing houses issued their loan certificates as they had in 1907. Deposits and output in the years around both episodes:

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

**In 1914 fourteen countries had a banking crisis, Britain, Germany and France among them, and the United States was not one of them.**

American deposits kept growing in 1914, whereas they had shrunk in 1908. Margaret Jacobson and Ellis Tallman describe 1914 as a banking panic that was avoided, and they put that down to temporary credit that reached a wide range of financial firms.[^jacobson]

The second tab is less comfortable. Output per person fell by almost a tenth in 1914, not far short of 1908, and unemployment rose to about where it had been then. Keeping the banks open did not keep the economy going. The outbreak of a war in Europe was a shock of its own, and emergency currency does nothing about that.

So I would be careful with the lesson usually drawn from 1907, that a lender of last resort, one that lends to banks when nobody else will, would have prevented the slump. The two episodes show that such a lender protects deposits. Beyond that, I would watch what came before the panic: how far short-term rates had risen, and how much of the system's deposits sat with firms that had no claim on help. The comparison rests on two years of output estimated long afterwards, and a revision of a few percent in 1908 or 1914 would change how close the two falls are. It would not turn either year into growth.

[^fedessay]: [Jon Moen and Ellis Tallman, The Panic of 1907, Federal Reserve History](https://www.federalreservehistory.org/essays/panic-of-1907){:target="_blank"}
[^odell]: [Kerry Odell and Marc Weidenmier, Real Shock, Monetary Aftershock, Journal of Economic History, 2004](https://doi.org/10.1017/S0022050704043062){:target="_blank"}
[^boe]: [Bank of England, changes in Bank Rate since 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xls){:target="_blank"}
[^formative]: [Federal Reserve History, The Fed's Formative Years](https://www.federalreservehistory.org/essays/feds-formative-years){:target="_blank"}
[^jacobson]: [Margaret Jacobson and Ellis Tallman, Liquidity Provision during the Crisis of 1914, Federal Reserve Bank of Cleveland, 2013](https://www.clevelandfed.org/publications/working-paper/2013/wp-1304-liquidity-provision-during-the-crisis-of-1914-private-and-public-sources){:target="_blank"}


### Data and method

**Source:** the American share prices, earnings and dividends are from Robert Shiller's [US stock market data](https://shillerdata.com/){:target="_blank"}, monthly from January 1871 to December 1913. Short-term and long-term interest rates, banking crisis years, money supply, unemployment and real GDP per person are from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025), yearly from 1850 to 1931, and American real GDP per person up to 2025 for the third tab of the output chart.

**How the series is built:** for these years the S&P Composite is the index that the Cowles Commission built in the 1930s from the shares listed in New York. Each value is the average of a month, and earnings and dividends are yearly figures spread over the months. The Global Macro Database joins historical and official sources into one yearly series per country. Its banking crisis years come from the crisis lists of earlier researchers.

**What I did to it:** I set share prices, earnings and dividends to 100 in September 1906, the highest month before the fall, and output per person, cash and deposits to 100 in 1907. Cash is M0 and deposits are M2 less M0. For the comparison with 1914 I counted the years from 1907 and from 1913 and set both to 100. The crisis count is the number of countries marked in a year.

**Limits:** monthly averages hide the worst days of October 1907, and yearly averages hide a Bank Rate of 7%. The dates of the corner, the run and the restriction of cash payments, the overnight rates, the cash reserves of the trust companies and their loss of deposits are from Moen and Tallman's essay and are not in the datasets. The dates and levels of Bank Rate are from the Bank of England's [list of changes in Bank Rate since 1694](https://www.bankofengland.co.uk/-/media/boe/files/monetary-policy/baserate.xls){:target="_blank"}. Output of these years is an estimate made long afterwards, and reconstructions differ by several percentage points for 1908.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads Shiller's data and the Global Macro Database directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Jon Moen and Ellis Tallman, "[The Bank Panic of 1907: The Role of Trust Companies](https://doi.org/10.1017/S0022050700011414){:target="_blank"}" (Journal of Economic History, 1992), which finds that the contraction of loans and deposits in New York was confined to the trust companies. Kerry Odell and Marc Weidenmier, "[Real Shock, Monetary Aftershock: The 1906 San Francisco Earthquake and the Panic of 1907](https://doi.org/10.1017/S0022050704043062){:target="_blank"}" (Journal of Economic History, 2004), for the gold flows of 1906 and the Bank of England's response. Margaret Jacobson and Ellis Tallman, "[Liquidity Provision during the Crisis of 1914: Private and Public Sources](https://www.clevelandfed.org/publications/working-paper/2013/wp-1304-liquidity-provision-during-the-crisis-of-1914-private-and-public-sources){:target="_blank"}" (Federal Reserve Bank of Cleveland, 2013), on the emergency currency and the clearing house certificates of 1914.

{% include ft-charts-script.html %}
