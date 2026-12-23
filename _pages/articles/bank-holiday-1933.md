---
title: "The 1933 Bank Holiday: How Closing Every Bank Ended the Runs"
seo_title: "1933 Bank Holiday Explained: Shares Rose 80% in Four Months"
date: 2027-10-19 15:00:00 +0200
last_modified_at: 2027-05-11
permalink: /articles/bank-holiday-1933
excerpt: "In March 1933 a new president closed every bank in the United States for a week. When the doors opened again, people queued to bring their savings back."
description: "The 1933 bank holiday explained with data: US broad money fell 33.5% in four years, shares rose 80% in the four months after and a 27% fall in prices ended."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Early in March 1933 Americans were taking their savings home in cash, and the country had a new president who had to find a way to make them stop."
cover:
  image: /assets/images/articles/bank-holiday-1933/cover.jpg
  alt: "A black and white photograph from 1931 of a dense crowd of people in hats filling the pavement and street in front of the American Union Bank in New York during a run on the bank."
  credit: "Crowd at the American Union Bank in New York during a bank run, 1931, National Archives photo, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:American_union_bank.gif"
  position: "50% 45%"
  creator: "National Archives and Records Administration"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On the first Saturday of March 1933 Franklin Roosevelt took office as president of the United States, in the fourth year of the Great Depression. In most states the banks were closed that day or limited what their customers could take out, and the twelve Federal Reserve Banks, which are supposed to help when the others run out of cash, kept their own doors locked.[^holiday]

A day and a half later Roosevelt closed every bank that was left. That sounds like the worst possible answer, since the thing depositors feared was that they could no longer get at their money. How did the country get to that point, and what did people do with their savings when the doors opened again?

## Three Years of Queues at the Counter

A bank lends out most of the money it is given, which works well as long as only a few customers come for their savings on the same day. Once people start to doubt a bank, each of them has a reason to be there before the others, and that can bring down a bank that had little wrong with it.

The first wave came in the autumn of 1930. Caldwell and Company, a financial group from Nashville that had lost a lot of money on shares, collapsed. Within a few weeks hundreds of banks had stopped paying out.[^panics] A year later Britain gave up the gold standard, the promise to exchange its notes for a fixed amount of gold, and people wondered whether the United States would be next. Foreigners swapped their dollars for gold, Americans took out cash, and a problem in some regions became a problem for the whole country.

Broad money is what people and companies hold: their notes and coin plus what is in their bank accounts. Base money is what the central bank makes: notes and coin plus the reserves of the banks. Both with 1929 at 100:

{% capture code_money %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01")

money = economics.get_money_supply(countries=["United States"])
money.columns = [column[0] for column in money.columns]
money.index = money.index.astype(str)
money = money[["M0", "M2"]]

fall = money.loc["1933"] / money.loc["1929"] - 1
recovery = money.loc["1937"] / money.loc["1933"] - 1
against_1929 = money.loc["1937"] / money.loc["1929"] - 1

change = money.pct_change()
broad_money = money["M2"]
back_above_1929 = broad_money.loc["1934":][broad_money.loc["1934":] > broad_money.loc["1929"]].index[0]

# as an index with 1929 at 100
index = (money / money.loc["1929"] * 100).loc["1925":"1937"]
change = change.loc["1925":"1937"]
```
{% endcapture %}
{% include ft-chart.html id="bh-money" src="/assets/data/article-charts.json" label="Broad money and base money of the United States, 1925 to 1937" code=code_money mcp="How did the M0 and M2 money supply of the United States change in each year from 1925 to 1937 in the Global Macro Database, and how much did M2 fall between 1929 and 1933?" %}

**By 1933 a third of the country's money had gone, and what had disappeared was money in bank accounts.**

Base money went up in the same years, as people kept notes at home and banks held on to whatever cash they had. A bank that expects a run lends as little as it can, and fewer loans mean fewer deposits. The central bank could have lent freely to banks in trouble, but its twelve regional banks did not agree on whether that was their job. In 1930 the one in Atlanta rushed cash to the towns where people were queuing, while the one in St. Louis refused to help banks that were not its members, and in its district hundreds of them failed.[^panics]

## A Quarrel in Detroit Spread to the Whole Country

Early in 1933 two banking groups in Detroit were losing deposits after bad loans on property. One of them asked Washington for a large loan. Henry Ford, the carmaker, had millions in the bank, and the officials wanted him to agree that he would only be paid back after the government. Ford refused and threatened to withdraw his money. The talks broke down, and on 14 February the governor of Michigan closed every bank in the state.[^fdic]

Depositors elsewhere could now expect the same in their own state. **Each state that closed its banks to stop the panic gave people in the neighbouring states a reason to hurry.** New York felt the strain most, and holders of dollars asked for gold, partly out of fear that the new president would make the dollar worth less.

On 1 March the head of the New York Fed, George Harrison, warned Washington that his bank's gold had fallen below the legal minimum. He wanted all banks closed so that the country could calm down. Only the president could order that, and Herbert Hoover, in his last days in office, refused to see the two officials who wanted to discuss it. Roosevelt did not seem willing to take the step before he was in charge either. The proclamation Roosevelt signed in the end was based on drafts made for Hoover.[^holiday]

## A Week of I.O.U.s Ended With a Talk on the Radio

For a week nobody could cash a cheque, pay money in or take it out. There was surprisingly little panic. Shops gave credit, a church in El Paso accepted I.O.U.s in the collection, and in the Bronx people who had been fined for a traffic offence chose a day in jail over parting with their cash.[^holiday]

On Thursday Congress passed the Emergency Banking Act. Few members had read it. In the House Henry Steagall waved what was reportedly the only copy above his head and shouted: "Here's the bill. Let's pass it."[^fdic] The law let the government decide which banks were sound enough to reopen, and let the Federal Reserve print notes against the loans and bonds those banks owned, so that they could pay out whatever was asked.

On Sunday evening Roosevelt explained it on the radio. He told his listeners in plain words what a bank does with their money and why some banks would open later than others, and he assured them that "it is safer to keep your money in a reopened bank than under the mattress".[^act] The next morning there were long queues again, this time of people bringing their cash back. By the end of the month about two thirds of what had been taken out in the last weeks of the panic had been returned.[^act]

The stock exchange had been closed as well, and on its first day open share prices rose more than on any day before.[^act] The S&P Composite, an index of large American companies, by month:

{% capture code_shares %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
shiller = shiller.loc[:"2025-12"]

price = shiller["Price"]
real_price = price / shiller["Consumer Price Index"]

peak = price.loc["1929":"1930"].idxmax()
low = price.loc["1929":"1935"].idxmin()
fall = price.loc[low] / price.loc[peak] - 1

after_the_holiday = price.loc["1933-07"] / price.loc["1933-03"] - 1
# the largest changes over four months in the whole dataset
largest_rises = (price / price.shift(4) - 1).sort_values(ascending=False).head(3)

july_against_peak = price.loc["1933-07"] / price.loc[peak] - 1
february_1937 = price.loc["1937-02"] / price.loc[peak] - 1
february_1937_real = real_price.loc["1937-02"] / real_price.loc[peak] - 1
back_above_peak = price.loc[low:][price.loc[low:] > price.loc[peak]].index[0]

# as an index with September 1929 at 100
index = (price / price.loc[peak] * 100).loc["1929-01":"1937-12"]
real_index = (real_price / real_price.loc[peak] * 100).loc["1929-01":"1937-12"]

# the same two indices to December 2025
long_index = (price / price.loc[peak] * 100).loc["1929-01":"2025-12"]
long_real_index = (real_price / real_price.loc[peak] * 100).loc["1929-01":"2025-12"]
latest = price.loc["2025-12"]
times_the_peak = latest / price.loc[peak]
times_the_peak_real = real_price.loc["2025-12"] / real_price.loc[peak]
price = price.loc["1929-01":"1937-12"]
```
{% endcapture %}
{% include ft-chart.html id="bh-shares" src="/assets/data/article-charts.json" label="S&P Composite by month, January 1929 to December 1937 and to December 2025" code=code_shares mcp="What was the S&P Composite price in each month from January 1929 to December 2025 in Robert Shiller's US stock market data, and how much did it rise between March 1933 and July 1933?" %}

**By July share prices were 80% higher than in March, and no other four months since 1871 come close.**

That looks more impressive than it was for most shareholders. A price that has lost four fifths of its value can almost double and still be far below where it came from. Someone who had bought at the top in September 1929 had to wait 25 years to see that price again. In December 2025 the index stood at about 220 times its level of September 1929, or about 12 times after allowing for the rise in consumer prices.

## The Dollar Let Go of Gold and Prices Stopped Falling

A farmer who had borrowed in 1929 still owed the same number of dollars, but his wheat or cotton brought in less and less. Loans that had been perfectly reasonable went bad that way, and the bank that had made them got into trouble too. Consumer prices with September 1929 at 100:

{% capture code_prices %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)

prices = shiller["Consumer Price Index"]
yearly_change = prices / prices.shift(12) - 1

lowest = prices.loc["1929":"1937"].min()
months_at_the_low = prices.loc["1929":"1937"][prices.loc["1929":"1937"] == lowest].index
fall = prices.loc["1933-03"] / prices.loc["1929-09"] - 1

# the months in a row with prices below their level of a year earlier
falling = yearly_change.loc["1930-06":"1933-10"]
all_below_zero = (falling < 0).all()

end_of_1933 = prices.loc["1933-12"] / prices.loc["1933-04"] - 1
october_1937 = prices.loc["1937-10"] / prices.loc["1933-04"] - 1
october_1937_against_1929 = prices.loc["1937-10"] / prices.loc["1929-09"] - 1

# as an index with September 1929 at 100
index = (prices / prices.loc["1929-09"] * 100).loc["1929-01":"1937-12"]
yearly_change = yearly_change.loc["1929-01":"1937-12"]
```
{% endcapture %}
{% include ft-chart.html id="bh-prices" src="/assets/data/article-charts.json" label="US consumer price index by month, January 1929 to December 1937" code=code_prices mcp="What was the consumer price index of the United States in each month from January 1929 to December 1937 in Robert Shiller's US stock market data, and what was its change on the same month a year earlier?" %}

**Consumer prices had dropped by more than a quarter since 1929, and in the spring of 1933 the fall ended.**

Reopening the banks was only part of the reason the fall ended. Six weeks after the bank holiday Roosevelt suspended the gold standard, and later that year the government started buying gold at ever higher prices to push the dollar down, with the aim of getting the prices of wheat and cotton up again. Critics called it immoral, while many economic historians have since concluded that it sped up the recovery.[^gold]

My reading is that the two steps belong together. The banks stopped losing deposits, and the central bank no longer had to defend a fixed amount of gold per dollar. Since the two came so close together, the price figures can't show how much each of them did.

## The Jobs Did Not Come Back With the Deposits

Savers were back within days, while people without work had to wait far longer. The unemployment rate by year:

{% capture code_economy %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1900-01-01")

unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly")
gdp = economics.get_gross_domestic_product(countries=["United States"])
deflator = economics.get_gross_domestic_product_deflator(countries=["United States"])

for data in (unemployment, gdp, deflator):
    data.index = data.index.astype(str)

unemployment = unemployment["United States"]
gdp = gdp["United States"]
deflator = deflator["United States"]
real_gdp = gdp / deflator

highest_year = unemployment.loc["1925":"1941"].idxmax()
below_ten_percent = unemployment.loc["1933":][unemployment.loc["1933":] < 0.10].index[0]

# the fall of GDP in dollars, split into output and prices
fall_in_dollars = gdp.loc["1933"] / gdp.loc["1929"] - 1
fall_in_output = real_gdp.loc["1933"] / real_gdp.loc["1929"] - 1
fall_in_prices = deflator.loc["1933"] / deflator.loc["1929"] - 1

growth_1934 = real_gdp.loc["1934"] / real_gdp.loc["1933"] - 1
recovery = real_gdp.loc["1937"] / real_gdp.loc["1933"] - 1
back_above_1929 = real_gdp.loc["1930":][real_gdp.loc["1930":] > real_gdp.loc["1929"]].index[0]

# as an index with 1929 at 100
gdp_index = (gdp / gdp.loc["1929"] * 100).loc["1925":"1941"]
real_gdp_index = (real_gdp / real_gdp.loc["1929"] * 100).loc["1925":"1941"]
unemployment = unemployment.loc["1925":"1941"]
```
{% endcapture %}
{% include ft-chart.html id="bh-economy" src="/assets/data/article-charts.json" label="Unemployment rate and GDP of the United States, 1925 to 1941" code=code_economy mcp="What was the unemployment rate of the United States in each year from 1925 to 1941 in the Global Macro Database, and how did nominal GDP and the GDP deflator change over those years?" %}

**In 1933 one in four American workers had no job, and unemployment did not fall below 10% until 1941.**

In 1936 the country produced as much as it had in 1929, and millions were still looking for work. A year later the economy went into recession again. The central bank had doubled the reserves that banks had to hold, the government had raised taxes, and economists still argue about which of these did the most damage.[^recession] Full employment only returned during the Second World War.

There were also fewer banks after the holiday, as some 4,000 never reopened.[^holiday] The trust that Roosevelt had asked for on the radio got a law behind it that June, when Congress set up the Federal Deposit Insurance Corporation. From the start of 1934 it guaranteed savings up to $2,500.[^fdic]

## Then and Now: In 2008 the Run Was Somewhere Else

That guarantee had its hardest test in the financial crisis that began in 2007, when American house prices fell and mortgages went bad. Broad money in the years after 1929 and after 2007, with share prices and unemployment on the other tabs:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1871-01-01", end_date="2025-12-31")

money = economics.get_money_supply(countries=["United States"])
money.columns = [column[0] for column in money.columns]
money.index = money.index.astype(str)
broad_money = money["M2"]

# broad money by years since the last year before each banking crisis, first year at 100
after_1929 = (broad_money.loc["1929":"1935"] / broad_money.loc["1929"] * 100).reset_index(drop=True)
after_2007 = (broad_money.loc["2007":"2013"] / broad_money.loc["2007"] * 100).reset_index(drop=True)

# the years between 1934 and 2013 in which broad money fell
change = broad_money.pct_change().loc["1934":"2013"]
years_with_a_fall = change[change < 0]

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
price = shiller["Price"]

# share prices by months since each peak, peak at 100
peak = price.loc["2007":"2008"].idxmax()
low = price.loc["2007":"2010"].idxmin()
fall = price.loc[low] / price.loc[peak] - 1
back_above_peak = price.loc[low:][price.loc[low:] > price.loc[peak]].index[0]
shares_after_1929 = (price.loc["1929-09":"1935-09"] / price.loc["1929-09"] * 100).reset_index(drop=True)
shares_after_2007 = (price.loc["2007-10":"2013-10"] / price.loc["2007-10"] * 100).reset_index(drop=True)

# consumer prices against a year earlier in the second episode
prices = shiller["Consumer Price Index"]
yearly_change = (prices / prices.shift(12) - 1).loc["2008":"2010"]
months_of_falling_prices = (yearly_change < 0).sum()

unemployment = economics.get_unemployment_rate(countries=["United States"], period="yearly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment["United States"]
unemployment_after_1929 = unemployment.loc["1929":"1935"].reset_index(drop=True)
unemployment_after_2007 = unemployment.loc["2007":"2013"].reset_index(drop=True)
```
{% endcapture %}
{% include ft-chart.html id="bh-then-now" src="/assets/data/article-charts.json" label="US broad money, share prices and unemployment after 1929 and after 2007" code=code_then_now mcp="How did the M2 money supply of the United States change from 1929 to 1935 and from 2007 to 2013 in the Global Macro Database, each as an index with the first year at 100, and what was the unemployment rate in each of those years?" %}

**This time the country's money kept growing, in every year from 2007 to 2013.**

The crisis was severe, with share prices cut in half and some of the best-known names on Wall Street gone. A few banks did lose deposits in a hurry, such as Washington Mutual, the largest American bank ever to fail. Most savers, however, were insured and had little reason to queue, and in October 2008 Congress raised the insured amount.

The run came where the insurance did not reach. When the investment bank Lehman Brothers failed, a money market fund that held its debt could no longer pay back every dollar in full. Investors had treated such funds as if they were savings accounts, and they pulled out hundreds of billions within days, until the government guaranteed these funds as well.[^fdic2008] Any money that can be asked back at any moment and isn't insured can leave like that, as [Mexico found out](/articles/tequila-crisis-1994) in 1994 when holders of its short-term debt lost faith in the peso.

If I had to follow a banking system under strain, I would look at whether broad money is still growing, because a long fall can mean that depositors are leaving. Next to that, I would look at how much of the money that can be withdrawn at once is covered by a guarantee people believe in. In 1933 it took a week with every bank closed to create that belief.

[^holiday]: [Federal Reserve History, Bank Holiday of 1933](https://www.federalreservehistory.org/essays/bank-holiday-of-1933){:target="_blank"}
[^panics]: [Federal Reserve History, Banking Panics of 1930-31](https://www.federalreservehistory.org/essays/banking-panics-1930-31){:target="_blank"}
[^fdic]: [FDIC, history of the years 1930 to 1939](https://www.fdic.gov/history/1930-1939){:target="_blank"}
[^act]: [Federal Reserve History, Emergency Banking Act of 1933](https://www.federalreservehistory.org/essays/emergency-banking-act-of-1933){:target="_blank"}
[^gold]: [Federal Reserve History, Roosevelt's Gold Program](https://www.federalreservehistory.org/essays/roosevelts-gold-program){:target="_blank"}
[^recession]: [Federal Reserve History, Recession of 1937-38](https://www.federalreservehistory.org/essays/recession-of-1937-38){:target="_blank"}
[^fdic2008]: [FDIC, history of the years 2000 to 2009](https://www.fdic.gov/history/2000-2009){:target="_blank"}

### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the M0 and M2 money supply, the unemployment rate, GDP, the GDP deflator and the banking crisis years of the United States, yearly, 1925 to 1941 and 2007 to 2013; Robert Shiller's [US stock market data](https://shillerdata.com/){:target="_blank"} for the S&P Composite and the consumer price index by month, 1929 to 1937 and 2007 to 2013, and for both to December 2025 in the longer share price chart, with the whole series from 1871 to December 2025 for the ranking of four-month changes.

**How the series is built:** the database joins historical sources for money, output and unemployment into one yearly series per country and takes its banking crisis years from the datings of earlier research. Shiller's share prices are monthly averages of daily closing prices, and his consumer price index is the one of the Bureau of Labor Statistics, rounded to one decimal.

**What I did to it:** I set M0 and M2 to 100 in 1929, and share prices and consumer prices to 100 in September 1929, the month share prices peaked. Share prices after consumer prices are the price divided by the consumer price index of the same month. GDP at constant prices is GDP in dollars divided by the GDP deflator. For the comparison with 2007 each series starts in the last year before the crisis, or in the month share prices peaked. The four-month change of share prices is calculated for every month from 1871 to December 2025.

**Limits:** money, output and unemployment are yearly, so the weeks of March 1933 are not in them, and the unemployment rate of the 1930s is an estimate made afterwards. The New York Stock Exchange was closed from 4 to 14 March 1933, so the monthly average for March mixes days before and after the holiday. Monthly averages also make every rise and fall of share prices smaller than it was from day to day. The dates of the proclamation and the laws, the number of banks that closed, the return of the notes, the rise of share prices on 15 March 1933 and the insured amount come from the sources in the notes and are not in the datasets.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** William Silber, "[Why Did FDR's Bank Holiday Succeed?](https://www.newyorkfed.org/research/epr/09v15n1/0907silb.html){:target="_blank"}" (Federal Reserve Bank of New York Economic Policy Review, 2009), which argues that the Emergency Banking Act worked as deposit insurance before there was any. Robert Jabaily, "[Bank Holiday of 1933](https://www.federalreservehistory.org/essays/bank-holiday-of-1933){:target="_blank"}" (Federal Reserve History, 2013), for the days from the Michigan holiday to the reopening. Milton Friedman and Anna Schwartz, [A Monetary History of the United States, 1867-1960](https://press.princeton.edu/books/paperback/9780691003542/a-monetary-history-of-the-united-states-1867-1960){:target="_blank"} (Princeton University Press, 1963), for the money supply through the whole period.

{% include ft-charts-script.html %}
