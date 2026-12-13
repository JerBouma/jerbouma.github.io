---
title: "The 1933 Bank Holiday: How Closing Every Bank Ended the Runs"
seo_title: "1933 Bank Holiday Explained: Shares Rose 80% in Four Months"
date: 2027-05-11 15:00:00 +0200
last_modified_at: 2027-05-11
permalink: /articles/bank-holiday-1933
excerpt: "On 6 March 1933 every bank in the United States was closed. Four months later share prices were 80% higher, and consumer prices, which had fallen 27% since 1929, had stopped falling."
description: "The 1933 bank holiday explained with data: US broad money fell 33.5% in four years, shares rose 80% in the four months after and a 27% fall in prices ended."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "After three years of bank runs, President Roosevelt closed every bank in the United States for a week and let only the sound ones reopen. The data shows what turned in that month and what took years longer."
key_points:
  - "Broad money in the United States fell 33.5% between 1929 and 1933 and grew 46.2% in the four years after the bank holiday of March 1933."
  - "Share prices rose 80.3% between March and July 1933, the largest rise over four months in Robert Shiller's monthly data from 1871 to 2025, and consumer prices stopped falling after a drop of 27.2% since September 1929."
  - "Jobs took far longer: unemployment was 24.9% in 1933 and did not come below 10% until 1941."
cover:
  image: /assets/images/articles/bank-holiday-1933/cover.jpg
  alt: "A black and white photograph from 1931 of a dense crowd of people in hats filling the pavement and street in front of the American Union Bank in New York during a run on the bank."
  credit: "Crowd at the American Union Bank in New York during a bank run, 1931, National Archives photo, public domain (cropped)"
  link: "https://commons.wikimedia.org/wiki/File:American_union_bank.gif"
  position: "50% 45%"
  creator: "National Archives and Records Administration"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On 6 March 1933, two days after he took office, President Franklin Roosevelt ordered every bank in the United States to close. In July, four months later, share prices were 80% higher than in March, the largest rise over four months in Robert Shiller's monthly data from 1871 to 2025.

What does it take to stop a run on a whole banking system? In 1933 it took a week in which no bank could pay out at all, followed by a promise that the ones that reopened were sound. Broad money had fallen by a third in four years and grew again from 1934, and a fall in consumer prices of 27% ended in the month of the holiday. Unemployment came down far more slowly. A run feeds on itself, because every depositor who expects the others to leave has a reason to leave first, which is why I think it is worth knowing how this one ended. I follow money, share prices, consumer prices, unemployment and output from 1925 to 1941 in the Global Macro Database and in Shiller's stock market data, and set the episode next to the banking crisis that began in 2007.

## Broad Money Fell 33.5% in Four Years and Then Grew 46.2%

The runs came in waves from the autumn of 1930. The FDIC's [history of the 1930s](https://www.fdic.gov/history/1930-1939){:target="_blank"} counts about 1,350 banks that suspended payments in 1930, 2,300 in 1931 and 1,450 in 1932. A deposit at a failed bank was lost or frozen for years, so people who still could took theirs out in notes, and that brought down banks that had been sound.

Two measures of money show what this did. Base money (M0) is what the central bank makes: notes, coin and the reserves of banks. Broad money (M2) is what people and companies hold, which is notes and coin plus their deposits. Both with 1929 at 100, and on the second tab the change of broad money per year:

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

**Broad money fell 33.5% between 1929 and 1933, and in the four years after the bank holiday it grew 46.2%.** Base money rose 20.1% in the years that broad money fell. There were more notes than before, and the money that disappeared was deposits.

The last wave was the worst. Michigan closed its banks on 14 February 1933, other states followed, and by the inauguration on 4 March banks in 37 states were closed or limited what a depositor could take out, according to the Federal Reserve's [history of the bank holiday](https://www.federalreservehistory.org/essays/bank-holiday-of-1933){:target="_blank"}. Roosevelt's proclamation of 6 March closed the rest. Congress passed the Emergency Banking Act on 9 March, which let the government examine every bank and reopen only the ones it judged sound, and let the Federal Reserve supply them with as many notes as they needed. On Sunday 12 March Roosevelt explained on the radio that the banks which reopened would be safe. They reopened between 13 and 15 March.

The public had taken $1.78 billion in notes out of the banks in the four weeks to 8 March, and by the end of the month about two thirds of that was [back](https://www.federalreservehistory.org/essays/emergency-banking-act-of-1933){:target="_blank"}, so people believed what they had been told.

The yearly data shows what followed: broad money grew 8.4% in 1934 and 15.1% in 1935. The repair was not complete, because in 1937 broad money was 2.7% below its level of 1929.

## Share Prices Rose 80% in the Four Months After

The change showed up first in the stock market. The New York Stock Exchange had closed together with the banks, and on 15 March, its first day open, the Dow Jones Industrial Average rose 15.34%. The S&P Composite by month, and on the second tab against its peak of September 1929, before and after consumer prices, with a third tab that runs this to December 2025:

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

**The index averaged 6.23 in March 1933 and 11.23 in July, a rise of 80.3%.** In the whole dataset no other four months come close to it. The next largest rise that does not overlap with these months is the 49.9% to September 1932.

Much of the size of that rise comes from how low it started. Share prices had fallen 84.8% between September 1929 and June 1932, and in March 1933 they were 80.1% below the peak.

After the rise of 80.3% they were 64.1% below it. A price that has lost four fifths can almost double and still have lost most of its value.

The recovery went on to February 1937, when the index stood 42.1% below September 1929, or 29.0% below it after consumer prices. It did not pass the level of September 1929 until September 1954.

In December 2025 the index averaged 6,853, which is about 219 times its level of September 1929, or 11.7 times after consumer prices.

## A 27% Fall in Consumer Prices Stopped in the Same Month

Falling prices had made every debt heavier, and they stopped falling when the banks reopened. A farmer or a company that borrowed in 1929 owed the same dollars out of an income that shrank with prices, and that turned good loans into bad ones. The consumer price index with September 1929 at 100, and on the second tab the change on a year earlier:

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

**Consumer prices fell 27.2% between September 1929 and March 1933, and March, April and May 1933 are the lowest months of the series.** Prices were below their level of a year earlier in each of the 41 months from June 1930 to October 1933, and through 1932 the fall was about 10% a year. By December 1933 they were 4.8% above the low.

The bank holiday can't take all the credit for that. On 20 April 1933, six weeks later, Roosevelt [suspended](https://www.federalreservehistory.org/essays/roosevelts-gold-program){:target="_blank"} the gold standard, so the dollar could fall against gold and other currencies. My reading is that the two belong together: the banks stopped losing deposits, and the dollar was no longer tied to a gold price that had asked for lower prices. The monthly index shows the turn and can't say how much each one did.

Prices did not go back to where they had been. In October 1937, their highest month of these years, they were 15.9% above the low and 15.6% below September 1929.

## Unemployment Peaked at 24.9% and Took Eight Years to Fall Below 10%

Money, shares and prices turned within months, while jobs took years. The unemployment rate by year, and on the second tab output in dollars and at constant prices:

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

**Unemployment was 3.2% in 1929 and 24.9% in 1933, and it did not come below 10% until 1941, when it was 9.9%.** It fell to 14.3% by 1937 and was back at 19.0% a year later.

Output recovered faster than jobs. GDP in dollars was 45.3% lower in 1933 than in 1929, which splits into 26.3% less output and prices that were 25.8% lower.

From 1933 output at constant prices grew 10.8% in the first year and 43.2% in four, and in 1936 it passed the level of 1929. In that year 16.9% of the labour force was without work, so producing as much as before did not mean the damage had been repaired.

The banking system that came out of the holiday was also much smaller. About 4,000 banks suspended payments in 1933, most of them before 16 March, and at the end of the year the country had just over 14,000 commercial banks, against 23,769 at the end of 1930.

The promise of March was made permanent in the Banking Act of 16 June 1933, which set up the Federal Deposit Insurance Corporation. From 1 January 1934 it insured deposits up to $2,500, and in the middle of that year the limit went to $5,000. In 1934 nine insured banks failed.

## Then and Now: In 2008 the Deposits Stayed

Deposit insurance kept the deposits in place in the banking crisis that began in 2007. Between 1934 and 2013 the Global Macro Database marks three years in which a banking crisis started in the United States, 1984, 1990 and 2007, and the last one put it to the test. Broad money by years since 1929 and since 2007, with share prices and unemployment on the other tabs:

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

**Broad money grew in every year from 2007 to 2013, by 47.6% in total, where it had fallen 33.5% in the four years after 1929.**

It grew 5.6% in 2008 and 10.3% in 2009, the two worst years of that crisis. Between 1934 and 2013 it fell in only two years, 0.1% in 1938 and 0.5% in 1949.

The deposits stayed because they were insured. On 3 October 2008 the insured amount [went](https://www.fdic.gov/history/2000-2009){:target="_blank"} to $250,000 from $100,000, and nobody with a deposit below the limit had a reason to queue.

The crisis was severe all the same. Share prices fell 50.8% between October 2007 and March 2009, and unemployment rose to 9.6% in 2010 from 4.6% in 2007.

But share prices were back above their peak in March 2013, after 65 months, where the peak of 1929 took 25 years. Consumer prices were below their level of a year earlier in eight months of 2009, against 41 months in a row after 1930.

The run of 2008 happened where the insurance did not reach: in money market funds and in the short-term borrowing of investment banks. Any money that is promised back at any moment and is not insured can leave in the same way, and it does not have to be a bank deposit, as the [holders of Mexico's short-term government paper showed in 1994](/articles/tequila-crisis-1994).

If I had to follow a banking system under strain, I would watch broad money, because it is where these two episodes differ. As long as it grows, the losses stay with the banks. When it falls for more than a year, as it did from 1930 to 1933, depositors are leaving and prices and output follow. Next to that, I would look at how much of the money that can be asked back on demand is covered by a guarantee people believe in. In 1933 it took a week with every bank closed to create that belief.


### Data and method

**Source:** the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025) for the M0 and M2 money supply, the unemployment rate, GDP, the GDP deflator and the banking crisis years of the United States, yearly, 1925 to 1941 and 2007 to 2013; Robert Shiller's [US stock market data](https://shillerdata.com/){:target="_blank"} for the S&P Composite and the consumer price index by month, 1929 to 1937 and 2007 to 2013, and for both to December 2025 in the longer share price chart, with the whole series from 1871 to December 2025 for the ranking of four-month changes.

**How the series is built:** the database joins historical sources for money, output and unemployment into one yearly series per country and takes its banking crisis years from the datings of earlier research. Shiller's share prices are monthly averages of daily closing prices, and his consumer price index is the one of the Bureau of Labor Statistics, rounded to one decimal.

**What I did to it:** I set M0 and M2 to 100 in 1929, and share prices and consumer prices to 100 in September 1929, the month share prices peaked. Share prices after consumer prices are the price divided by the consumer price index of the same month. GDP at constant prices is GDP in dollars divided by the GDP deflator. For the comparison with 2007 each series starts in the last year before the crisis, or in the month share prices peaked. The four-month change of share prices is calculated for every month from 1871 to December 2025.

**Limits:** money, output and unemployment are yearly, so the weeks of March 1933 are not in them, and the unemployment rate of the 1930s is an estimate made afterwards. The New York Stock Exchange was closed from 4 to 14 March 1933, so the monthly average for March mixes days before and after the holiday. Monthly averages also make every rise and fall of share prices smaller than it was from day to day. The dates of the proclamation and the laws, the counts of banks, the return of the notes, the rise of the Dow Jones on 15 March 1933 and the insured amounts come from the sources linked in the text and are not in the datasets.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** William Silber, "[Why Did FDR's Bank Holiday Succeed?](https://www.newyorkfed.org/research/epr/09v15n1/0907silb.html){:target="_blank"}" (Federal Reserve Bank of New York Economic Policy Review, 2009), which argues that the Emergency Banking Act worked as deposit insurance before there was any. Robert Jabaily, "[Bank Holiday of 1933](https://www.federalreservehistory.org/essays/bank-holiday-of-1933){:target="_blank"}" (Federal Reserve History, 2013), for the days from the Michigan holiday to the reopening. Milton Friedman and Anna Schwartz, [A Monetary History of the United States, 1867-1960](https://press.princeton.edu/books/paperback/9780691003542/a-monetary-history-of-the-united-states-1867-1960){:target="_blank"} (Princeton University Press, 1963), for the money supply through the whole period.

{% include ft-charts-script.html %}
