---
title: "The Credit Crunch of 1966: When Mortgage Money Ran Out"
seo_title: "Credit Crunch of 1966: How Rate Caps Cut Off Housing"
date: 2034-03-21 15:00:00 +0100
last_modified_at: 2034-03-21
permalink: /articles/credit-crunch-1966
excerpt: "In 1966 market rates rose above the legal limit on what banks and savings institutions could pay savers. Deposits left, mortgage money dried up and US housing starts fell by two-fifths in less than a year."
description: "The credit crunch of 1966 in data: the Fed raised rates, deposit rate caps held, savers left and US housing starts fell 43% from 1965 to October 1966."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1966 the Federal Reserve leaned against an overheating economy while a legal cap kept the rates paid to savers in place. The money did not wait, and the builders found out first."
cover:
  image: /assets/images/articles/credit-crunch-1966/cover.jpg
  alt: "Colour photograph from March 1966 of Federal Reserve chairman William McChesney Martin reading the oath to Andrew Brimmer, who raises his right hand, while Brimmer's wife holds the Bible and President Lyndon Johnson stands beside them."
  credit: "Andrew Brimmer sworn in to the Federal Reserve Board by William McChesney Martin, with Lyndon B. Johnson, 9 March 1966, Robert Knudsen, public domain (LBJ Library via Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Andrew_Brimmer_Swearing_In.jpg"
  position: "50% 35%"
  creator: "Robert LeRoy Knudsen"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In early December 1965 the Federal Reserve's Board voted four to three to raise its discount rate, the rate at which it lent to banks, from 4% to 4.5%. President Lyndon Johnson was recovering from gallbladder surgery at his ranch in Texas, and he called the Fed's chairman, William McChesney Martin, down to see him. "You've got me in a position where you can run a rapier into me and you've done it," Johnson told him.[^richmond] Martin held his ground.

What followed in 1966 became known as the first credit crunch of the post-war years. As interest rates rose, they went past a legal ceiling on what banks could pay their savers, and savings institutions could not keep up either. Money left the institutions that lent to homebuyers, and the number of new homes started fell by about two-fifths in less than a year. In late August the market for municipal bonds came close to a panic. It is an example of what happens when the law holds down the rate paid in one part of the financial system while rates everywhere else rise. Savers move their money, and the borrowers who depended on it lose their credit. This is that story in the Federal Reserve's daily rates from the Bank for International Settlements, the Census Bureau's monthly housing starts and Robert Shiller's stock market data, from 1963 to 1971.

## Washington Wanted Growth, the Fed Saw Inflation

Johnson had cut taxes in 1964 and then raised spending on two fronts at once: his Great Society programmes at home and a war that grew far faster than his budget admitted. By 1965 unemployment was close to 4% and prices had started to rise. In the first nine months of 1966 consumer prices rose at an annual rate of almost 4%, more than twice the pace of 1965.[^burger]

Martin thought the government should raise taxes to pay for the war, and that the Fed could not wait for that to happen before acting against inflation. Johnson held off, and a tax rise only passed Congress in 1968. So through 1966 the Fed fought inflation on its own, with tighter money.

## The Market Rate Went Past What Savers Could Be Paid

The Fed's squeeze showed most directly in the federal funds rate, the rate at which banks lend each other money overnight. It went up all through 1966, and longer rates followed:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="1971-12-31")

policy_rate = economics.get_central_bank_policy_rate(period="daily")
fed_funds = policy_rate["United States"].dropna()
fed_funds.index = fed_funds.index.to_timestamp()
fed_funds = fed_funds.resample("MS").mean().loc["1963-01":"1968-12"]

long_rate = economics.get_long_term_interest_rate(period="monthly")
long_rate = long_rate.loc["1963-01":"1968-12", "United States"]
```
{% endcapture %}
{% include ft-chart.html id="cc66-rates" src="/assets/data/article-charts.json" label="US federal funds rate and 10-year Treasury yield, monthly averages from 1963 to 1968" code=code_rates mcp="What was the daily central bank policy rate of the United States in the BIS data from 1963 to 1968 as monthly averages, and what was the US long-term interest rate in each month of those years according to the OECD?" %}

**The federal funds rate went from about 4% in 1965 to 5.7% in November 1966.**

That rise alone would not have caused much trouble. The problem was a rule from the 1930s called Regulation Q, which set the most a bank could pay on a deposit. When rates in the market went past that ceiling, a saver could earn more by buying a Treasury bill than by leaving money in the bank. In July 1966 the rate on large certificates of deposit, the time deposits that companies and big savers held, rose above the ceiling of 5.5%. Three times earlier in the decade the Fed had raised the ceiling when that happened. This time it refused, and banks could no longer hold on to that money.[^burger]

The savings and loan associations, which lent mostly to homebuyers, were in a worse spot. Their money was tied up for decades in fixed-rate mortgages at about 6% or less, so they could not afford to pay savers much more. Savers took their money out of these institutions to buy Treasury bills and other paper that paid the market rate. Economists called this disintermediation, which simply means savers going around the banks to lend directly to the market. In 1966 the money coming into the savings institutions fell by a record amount.[^burger]

## Housing Starts Fell by Two-Fifths

A savings and loan with no new deposits makes no new mortgages, and without a mortgage nobody buys a newly built house. The builders felt it within months:

{% capture code_housing %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1959-01-01", end_date="2025-12-31")

housing_starts = economics.get_housing_starts()
housing_starts.index = housing_starts.index.astype(str)

to_1968 = housing_starts.loc["1963-01-01":"1968-12-01", "United States"]
to_2025 = housing_starts.loc["1959-01-01":"2025-12-01", "United States"]
```
{% endcapture %}
{% include ft-chart.html id="cc66-housing" src="/assets/data/article-charts.json" label="US housing starts per month at a yearly pace, 1963 to 1968 and 1959 to 2025" code=code_housing mcp="How many housing starts did the United States have in each month from 1963 to 1968 and from 1959 to 2025 according to the Census Bureau, what was the average of 1965, in which month of 1966 were they lowest and what were they in December 2025?" %}

**In 1965 builders started homes at a pace of about 1.5 million a year, and by October 1966 that had fallen to 843,000, about two-fifths less.**

Congress then did the opposite of lifting the caps. In September 1966 it put ceilings on the savings institutions too, set a little higher than those for banks, in the hope that savers would move their money from banks to the lenders that financed homes.[^gilbert] It was meant as a temporary measure and stayed for 20 years. Whether the lost deposits really caused the fall in building became a debate among economists, and some later studies found the link weaker than the people of 1966 believed. My reading is that the timing is hard to explain any other way, but the data shows the timing, not the cause.

By the autumn of 1967 starts were back at the pace of 1965. Over the decades since, the number has swung with almost every rise in rates. In December 2025 builders started homes at a pace of about 1.4 million a year, a little below the level of 1965, when the country had far fewer people.

## In August the Bond Market Seized Up

The banks had a second problem. Companies wanted to borrow more than ever, and the banks had just lost the deposits they would have lent. To raise cash they started selling the municipal bonds they had bought over the years, the debts of states and cities. That market had few buyers at the best of times. Burger, who studied the episode for the St. Louis Fed a few years later, called what followed in the second half of August "a classic liquidity crisis in the municipal bond market".[^burger] The stock market had been falling since the start of the year:

{% capture code_stocks %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="1971-12-31")

shiller = economics.get_shiller_stock_market_data()
shiller.index = shiller.index.astype(str)
sp_composite = shiller.loc["1965-01":"1967-12", "Price"]
```
{% endcapture %}
{% include ft-chart.html id="cc66-stocks" src="/assets/data/article-charts.json" label="S&P Composite index, monthly averages from 1965 to 1967" code=code_stocks mcp="What was the S&P Composite price in each month from 1965 to 1967 in Robert Shiller's US stock market data, and in which months of 1966 was it highest and lowest?" %}

**From January to October 1966 the index lost about a sixth of its value on monthly averages.**

On 1 September the presidents of the twelve Federal Reserve Banks sent a letter to their member banks. It said the economy would be better served "by a slower rate of expansion of bank loans to business", and that the Fed would keep this in mind when banks came to borrow from it.[^letter] The Fed meant it as an offer, with the discount window open to banks that cut business lending instead of selling bonds. The Wall Street Journal read it as a threat, under the headline "Reserve Board Tells Banks to Curb Loans, Threatens Less Lending to Ones That Don't".[^burger] Either way, the worst of the selling was over by then.

In the late autumn the Fed moved towards easier money, and in the spring of 1967 it cut the discount rate back to 4%.[^richmond] The economy slowed in the first half of 1967, enough for some to call it a mini-recession, but it never became a recession by the official count. By the summer of 1967 the stock market was back at its level of January 1966.

## Then and Now: The Crunch Came Back in 1969

The same thing happened three years later, at higher rates. The Fed started tightening again at the end of 1967, inflation kept rising, and by September 1969 the federal funds rate averaged 9%. The deposit ceilings were still in place, and the money left the savings institutions again:

{% capture code_then_now %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1960-01-01", end_date="1971-12-31")

housing_starts = economics.get_housing_starts()
housing_starts.index = housing_starts.index.astype(str)
starts = housing_starts["United States"]

from_1965 = starts.loc["1965-12-01":].iloc[:37].reset_index(drop=True)
from_1969 = starts.loc["1969-01-01":].iloc[:37].reset_index(drop=True)

policy_rate = economics.get_central_bank_policy_rate(period="daily")
fed_funds = policy_rate["United States"].dropna()
fed_funds.index = fed_funds.index.to_timestamp()
fed_funds = fed_funds.resample("MS").mean().loc["1968-01":"1971-12"]
```
{% endcapture %}
{% include ft-chart.html id="cc66-then-now" src="/assets/data/article-charts.json" label="US housing starts by months from their peaks of December 1965 and January 1969, and the federal funds rate from 1968 to 1971" code=code_then_now mcp="What were US housing starts in each month from December 1965 to December 1968 and from January 1969 to January 1972 according to the Census Bureau, and what was the daily central bank policy rate of the United States in the BIS data from 1968 to 1971 as monthly averages?" %}

**From January 1969 to January 1970 housing starts fell by almost two-fifths, close to the fall of 1966.**

This time a large company failed as well. When the Penn Central railroad went bankrupt in June 1970, investors pulled back from the short-term debt of companies, and the Fed lifted the ceiling on large short-term deposits so that banks could pay what it took to attract money and lend it to the companies that could no longer borrow.[^gilbert] The ceilings on large deposits were gone by 1973. The rest were phased out from 1980 and ended in March 1986, by which time money market funds, which paid market rates, had drawn away much of the savings.[^gilbert]

For a professional, the series to watch for a crunch of this kind are the gap between what banks pay on deposits and what a Treasury bill pays, the flow of money out of deposits into the market, and housing starts as the first part of the economy to feel it. Next to that, a professional would watch who relies on those deposits for credit, because in 1966 and 1969 it was the homebuyers who were cut off first.

[^richmond]: [Helen Fessenden, "1965: The Year the Fed and LBJ Clashed", Econ Focus, Federal Reserve Bank of Richmond, third and fourth quarter 2016](https://www.richmondfed.org/publications/research/econ_focus/2016/q3-4/federal_reserve){:target="_blank"}
[^burger]: [Albert E. Burger, "A Historical Analysis of the Credit Crunch of 1966", Federal Reserve Bank of St. Louis Review, September 1969](https://fedinprint.org/item/fedlrv/24856){:target="_blank"}
[^letter]: [Board of Governors of the Federal Reserve System, "Federal Reserve System to support slower expansion rate of bank loans to business", press release of 1 September 1966](https://fraser.stlouisfed.org/title/press-releases-board-governors-federal-reserve-system-9237/federal-reserve-system-support-slower-expansion-rate-bank-loans-business-697466){:target="_blank"}
[^gilbert]: [R. Alton Gilbert, "Requiem for Regulation Q: What It Did and Why It Passed Away", Federal Reserve Bank of St. Louis Review, February 1986](https://fedinprint.org/item/fedlrv/24810){:target="_blank"}

### Data and method

**Source:** daily central bank policy rates from the [Bank for International Settlements](https://data.bis.org/){:target="_blank"}, 1963 to 1971 for the United States; monthly long-term interest rates from the [OECD](https://data-explorer.oecd.org/){:target="_blank"}; monthly housing starts from the US Census Bureau's [New Residential Construction](https://www.census.gov/construction/nrc/index.html){:target="_blank"} survey, 1959 to 2025; and the monthly S&P Composite from [Robert Shiller's US stock market data](http://www.econ.yale.edu/~shiller/data.htm){:target="_blank"}, 1965 to 1967.

**How the series is built:** for these years the BIS reports the effective federal funds rate, the rate at which banks lent each other reserves overnight, because the Fed did not yet set a target for it. The long-term rate is the yield on 10-year Treasury bonds. Housing starts count new private homes whose foundations were begun in a month, seasonally adjusted and given at the pace of a whole year. Shiller's index is the monthly average of the daily closes of the S&P Composite, the forerunner of the S&P 500.

**What I did to it:** the daily federal funds rate is shown as the average of each month. The fall in housing starts compares October 1966 with the average month of 1965. In Then and Now, both episodes are lined up on the month starts peaked, December 1965 and January 1969.

**Limits:** monthly averages smooth out the worst days, so the stock market fell further from its highest to its lowest day than the chart shows. The Regulation Q ceilings, the flows out of the savings institutions and the strain in the municipal bond market come from the sources, not from the data, and the data cannot show how much of the fall in building came from lost deposits rather than from higher mortgage rates.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads these sources directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Albert Wojnilower, "[The Central Role of Credit Crunches in Recent Financial History](https://www.brookings.edu/articles/the-central-role-of-credit-crunches-in-recent-financial-history/){:target="_blank"}" (Brookings Papers on Economic Activity, 1980), on the crunches of 1966, 1969, 1974 and 1980 from a Wall Street economist who lived through them. R. Alton Gilbert, "[Requiem for Regulation Q: What It Did and Why It Passed Away](https://fedinprint.org/item/fedlrv/24810){:target="_blank"}" (Federal Reserve Bank of St. Louis Review, 1986), on how the deposit ceilings worked and why they were dropped.

{% include ft-charts-script.html %}
