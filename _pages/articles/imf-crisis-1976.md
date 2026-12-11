---
title: "The 1976 IMF Crisis: Why Britain Asked for a Loan"
seo_title: "1976 IMF Crisis: Why the UK Borrowed $3.9 Billion"
date: 2028-07-04 15:00:00 +0200
last_modified_at: 2028-07-04
permalink: /articles/imf-crisis-1976
excerpt: "On 28 October 1976 a pound cost $1.5686, 22.5% less than ten months earlier. Prices had risen 24.2% in 1975, the public sector borrowed 6.3% of GDP and the reserves covered less than a month of imports. Britain asked the IMF for $3.9 billion."
description: "The 1976 IMF crisis in the UK: inflation of 24.2% in 1975, a pound that fell 22.5% to $1.5686, a lending rate of 15% and a $3.9 billion loan from the IMF."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A rich country with its own currency went to the International Monetary Fund for the largest loan the Fund had been asked for. The data shows how it got there, and how quickly the pound and the reserves recovered once the loan was agreed."
key_points:
  - "Consumer prices in the United Kingdom rose 24.2% in 1975, against 9.1% in the United States, and the public sector borrowed 6.3% of GDP that year."
  - "A pound cost $2.0231 on 31 December 1975 and $1.5686 on 28 October 1976, 22.5% less. The Bank of England's Minimum Lending Rate went from 9% in March to 15% on 7 October."
  - "The reserves went from $6.2 billion at the end of 1976 to $23.8 billion a year later, but the loan did not end inflation: prices rose 21.9% in the year to May 1980."
cover:
  image: /assets/images/articles/imf-crisis-1976/cover.jpg
  alt: "Black and white photograph of James Callaghan in a pinstripe suit and heavy glasses speaking behind a row of microphones at a press conference, gesturing with both hands."
  credit: "Prime Minister James Callaghan at a press conference after the European Council in The Hague, 30 November 1976, photo by Bert Verhoeff for Anefo, Nationaal Archief, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Persconferentie_na_afloop_Overleg_van_de_9_,_Den_Haag_Callaghan_(oa_met_Enge,_Bestanddeelnr_928-9157.jpg"
  position: "60% 30%"
  creator: "Bert Verhoeff / Anefo"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

On 28 October 1976 a pound cost $1.5686, the lowest close in a daily series that starts in 1965 and 22.5% below the $2.0231 of 31 December 1975. A month earlier, on 29 September, the British government had announced that it would ask the International Monetary Fund for $3.9 billion, the largest loan the Fund had been asked for up to then.

Why did Britain need the IMF? Prices had risen 24.2% in 1975, the public sector borrowed 6.3% of GDP that year, and foreigners sold pounds faster than the Bank of England could buy them: at the end of 1976 the reserves paid for less than one month of imports. A government that borrows in its own currency can always print the money to repay its own citizens, but it cannot print the dollars that foreign holders of its currency ask for, and that is where Britain ran out. I follow the episode from 1970 to 1982 with the Bank of England's millennium dataset, the daily exchange rates and policy rates of the Bank for International Settlements, the OECD's consumer prices and bond yields and the World Bank's reserve data.

## Prices Rose 24% in 1975

The pound's fall started with prices. Consumer prices in the United Kingdom were 26.9% higher in August 1975 than a year earlier, the highest reading of the monthly series. The twelve-month change of the consumer price index, with the yearly rate next to that of the United States and Germany in the second tab:

{% capture code_inflation %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1990-12-31")

# the monthly consumer price index of the OECD and its change on the same month a year earlier
index = economics.get_consumer_price_index(countries="United Kingdom", period="monthly", oecd_source=True)
index.index = index.index.astype(str)
monthly = index["United Kingdom"].pct_change(12).loc["1970-01":"1982-12"]

highest = monthly.idxmax(), monthly.max()

# the yearly rate next to that of the United States and Germany
yearly = economics.get_inflation_rate(countries=["United Kingdom", "United States", "Germany"], period="yearly")
yearly.index = yearly.index.astype(str)
yearly = yearly.loc["1970":"1982"]

# the dollar price of a barrel of oil in the Bank of England's millennium dataset
oil = economics.get_millennium_of_macroeconomic_data(series="$ Oil prices")
oil.index = oil.index.astype(str)
oil = oil.loc["1970":"1982"]
```
{% endcapture %}
{% include ft-chart.html id="imf-inflation" src="/assets/data/article-charts.json" label="Consumer price inflation in the United Kingdom, monthly from 1970 to 1982, and the yearly rate of the United Kingdom, the United States and Germany" code=code_inflation mcp="What was the change on a year earlier of the OECD monthly consumer price index of the United Kingdom in each month from January 1970 to December 1982, in which month was it highest, and what was the yearly inflation rate of the United Kingdom, the United States and Germany from 1970 to 1982?" %}

**Over the whole of 1975 prices rose 24.2%, against 9.1% in the United States and 5.9% in Germany.** All three had paid the same oil bill: a barrel went from $3.29 in 1973 to $11.58 in 1974. The British rate had already been 9.2% in 1973, and wages then followed prices up under agreements that tied pay to the cost of living. That is the usual account, and the price series can only show the result.

For a currency the gap with other countries matters more than the level. Fifteen percentage points more inflation than the United States in one year means British goods become 15% dearer abroad unless the pound falls by about as much. A limit on pay rises of £6 a week from the summer of 1975 brought the monthly rate down to 12.9% in July 1976. It was 17.7% again in June 1977.

## The Public Sector Borrowed 6% of GDP

The government's own accounts went the same way as prices. Total public spending was 39.0% of GDP in 1973 and 46.5% in 1975, a rise of 7.6 percentage points in two years, and receipts did not keep up. The balance of the public sector and the current account, the country's balance with the rest of the world, with spending and receipts in the second tab:

{% capture code_deficits %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1990-12-31")

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)
millennium = millennium.loc["1970":"1982"]

# net lending (above zero) or borrowing (below zero) of the public sector, and the current account
balances = millennium[
    [
        "Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)",
        "Current account (as a % of nominal GDP)",
    ]
]

budget = millennium[
    [
        "Public sector Total Managed Expenditure (as a % of nominal GDP)",
        "Public Sector Total Receipts (as a % of nominal GDP)",
    ]
]
```
{% endcapture %}
{% include ft-chart.html id="imf-deficits" src="/assets/data/article-charts.json" label="Public sector balance and current account of the United Kingdom as a share of GDP, 1970 to 1982, and public spending and receipts" code=code_deficits mcp="In the Bank of England's millennium of macroeconomic data, what were public sector net lending or borrowing, the current account, total managed expenditure and total public sector receipts of the United Kingdom, each as a share of GDP, in every year from 1970 to 1982?" %}

**The public sector borrowed 6.3% of GDP in 1975 and 5.9% in 1976, against 3.4% in 1973.** Much of that had to be raised by selling government bonds, in a year in which prices rose faster than any bond paid.

The current account tells a different story from the one I expected. Its deficit was largest in 1974, at 3.8% of GDP, the year of the oil bill, and it had shrunk to 0.9% in 1976. So the country's borrowing abroad was getting smaller when the pound fell hardest. The pressure came from pounds that foreigners already held. Central banks abroad kept part of their reserves in London as 'sterling balances', and they could sell those at any moment. The central banks of the oil-exporting countries alone [ran theirs down](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1977/economic-commentary-qb-1977-q1.pdf){:target="_blank"} by £1,390 million in 1976.

## The Pound Lost 22.5% in Ten Months

The pound had floated since 23 June 1972 and had lost ground in most years, but 1976 was different in speed. Dollars per pound from 1972 to 1980, with 1976 and 1977 in the second tab and the rate after inflation in the third:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1990-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the BIS quotes pounds per dollar, so the price of a pound in dollars is its inverse
pound = 1 / rates["United Kingdom"].dropna()

# the BIS gives the D-mark before 1999 in euros at the fixed rate of 1.95583 D-marks per euro
pound_in_marks = (pound * rates["Germany"] * 1.95583).dropna()

fall_in_dollars = pound.loc["1976-10-28"] / pound.loc["1975-12-31"] - 1
fall_in_marks = pound_in_marks.loc["1976-10-28"] / pound_in_marks.loc["1975-12-31"] - 1
largest_falls_of_1976 = pound.pct_change().loc["1976-01-01":"1976-12-31"].nsmallest(2)

# the yearly average rate before and after the difference in consumer prices, with 1972 at 100
millennium = economics.get_millennium_of_macroeconomic_data(series=["$/£ exchange rate", "Real $/£ exchange rate"])
millennium.index = millennium.index.astype(str)
millennium = millennium.loc["1970":"1982"]
nominal_and_real = millennium / millennium.loc["1972"] * 100

pound = pound.loc["1972-01-03":"1980-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="imf-pound" src="/assets/data/article-charts.json" label="US dollars per pound, daily from 1972 to 1980, and the yearly nominal and real rate from 1970 to 1982" code=code_pound mcp="What was the daily BIS exchange rate of the United Kingdom against the US dollar from 3 January 1972 to 31 December 1980 expressed as dollars per pound, on which day was it lowest, by how much did it change between 31 December 1975 and 28 October 1976, and what were the yearly nominal and real dollar exchange rates of the pound in the Bank of England's millennium of macroeconomic data from 1970 to 1982?" %}

The year went in three steps. On Friday 5 March a pound closed at $2.0068. On Monday 8 March it closed at $1.9421, 3.2% lower and the first close under two dollars in the series. By 3 June it was at $1.7141, and on 7 June the Chancellor of the Exchequer, Denis Healey, [announced](https://api.parliament.uk/historic-hansard/commons/1976/jun/07/lb-sterling){:target="_blank"} a credit of $5.3 billion from the central banks of the other large economies. It ran for three months and could be extended once, so whatever was drawn had to be repaid in December. Britain drew $1,545 million of it, and the IMF was the only place left to refinance that.

The third step came in the autumn. On 28 September, with the pound at $1.6617, Healey [turned back at Heathrow](https://www.omfif.org/2016/09/when-britain-went-bust/){:target="_blank"} instead of flying to the annual meeting of the IMF, and the application to the Fund was announced the next day. On Monday 25 October the pound lost another 3.5% in a day, the largest fall of the year, after [a newspaper report](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1976/financial-review-qb-1976-q4.pdf){:target="_blank"} that the Fund considered $1.50 the right rate.

**From 31 December 1975 to 28 October 1976 the pound lost 22.5% against the dollar and 29.1% against the D-mark.** The third tab puts that in proportion. The average rate of 1976 was 27.9% below that of 1972, but after the difference between British and American prices it was only 4.9% lower. Nearly all of the fall made up for inflation that had already happened, so in real terms the pound of 1976 was about as expensive as the pound of 1972. It had just covered four years of price differences in ten months.

## Minimum Lending Rate Went to 15%

Defending a currency with reserves the country does not have leaves the interest rate. Minimum Lending Rate was the rate at which the Bank of England lent to the money market. That rate from 1972 to 1980, with the yield on long-term government bonds in the second tab:

{% capture code_rate %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1990-12-31")

# Bank Rate and, from October 1972, Minimum Lending Rate on each day
policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
lending_rate = policy_rates["United Kingdom"].dropna()

# the days on which the rate changed in 1976 and 1977
changes = lending_rate[lending_rate.diff() != 0].loc["1976-01-01":"1977-12-31"]
highest_before = lending_rate.loc[:"1976-10-06"].max()

lending_rate = lending_rate.loc["1972-01-03":"1980-12-31"]

# the monthly average yield on long-term government bonds
bond_yield = economics.get_long_term_interest_rate(countries="United Kingdom", period="monthly")
bond_yield.index = bond_yield.index.astype(str)
bond_yield = bond_yield.loc["1972-01":"1980-12"]
```
{% endcapture %}
{% include ft-chart.html id="imf-rate" src="/assets/data/article-charts.json" label="Bank Rate and Minimum Lending Rate of the Bank of England, daily from 1972 to 1980, and the monthly yield on long-term government bonds" code=code_rate mcp="What was the central bank policy rate of the United Kingdom in the daily BIS data from 3 January 1972 to 31 December 1980 and on which days did it change in 1976 and 1977, and what was the monthly long-term interest rate of the United Kingdom from January 1972 to December 1980?" %}

**The rate was 9% on 8 March 1976 and 15% on 7 October, the highest the Bank of England had set up to then.** The earlier record was the 13% of November 1973. The bond market moved with it: the yield on long-term government bonds averaged 12.1% in February and 15.7% in October. Investors had stopped buying new government bonds over the summer, and a government that borrows 5.9% of GDP needs them every week.

Higher rates were one part of the price, and spending was the other. In a [speech to his party's conference](https://clok.uclan.ac.uk/id/eprint/11234/5/5974_Meredith.pdf){:target="_blank"} in Blackpool on 28 September, the day Healey turned back, the Prime Minister, James Callaghan, said of spending a way out of a recession: "I tell you in all candour that that option no longer exists." On 15 December Healey [told the House of Commons](https://api.parliament.uk/historic-hansard/commons/1976/dec/15/public-expenditure){:target="_blank"} what had been agreed with the Fund: public spending programmes £1 billion lower in the coming financial year and £1.5 billion lower in the one after, the sale of part of the public holding of shares in British Petroleum, and limits on public borrowing and on the growth of credit.

## The Reserves Nearly Quadrupled in a Year

What happened next was faster than anyone in the negotiations had assumed. The reserves of the United Kingdom at the end of each year, and in the second tab the number of months of imports they could pay for:

{% capture code_reserves %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1990-12-31")

# total reserves including gold at the end of the year, in millions of US dollars
reserves = economics.get_foreign_exchange_reserves(countries="United Kingdom")
reserves.index = reserves.index.astype(str)
reserves = reserves.loc["1970":"1982"]

times_higher = reserves.loc["1977"] / reserves.loc["1976"]

# the same reserves in months of imports
import_cover = economics.get_reserves_import_cover(countries="United Kingdom")
import_cover.index = import_cover.index.astype(str)
import_cover = import_cover.loc["1970":"1982"]
```
{% endcapture %}
{% include ft-chart.html id="imf-reserves" src="/assets/data/article-charts.json" label="Total reserves of the United Kingdom at the end of each year from 1970 to 1982, in US dollars and in months of imports" code=code_reserves mcp="What were the total reserves including gold of the United Kingdom at the end of each year from 1970 to 1982 according to the World Bank, and how many months of imports did they cover in each of those years?" %}

**The reserves were $6.2 billion at the end of 1976, less than one month of imports, and $23.8 billion at the end of 1977, 3.8 times as much.** The IMF approved the loan on 3 January 1977, for 3,360 million special drawing rights, the Fund's own unit, over two years. Once it was in place the selling stopped and money came back into London, and the reserves grew by far more than Britain borrowed. On 26 October 1977 Healey [said](https://api.parliament.uk/historic-hansard/commons/1977/oct/26/imf-standby){:target="_blank"} that the next instalment would not be taken up. According to the Treasury 1,640 million special drawing rights had been drawn by then, just under half.

The other series turned as well. Minimum Lending Rate was 5% on 17 October 1977, a year and ten days after its 15%. The bond yield averaged 10.3% that month. A pound cost $1.9091 at the end of 1977 and was back above two dollars on 20 October 1978.

Public spending fell from 46.1% of GDP in 1976 to 42.8% in 1977, and public borrowing from 5.9% to 3.7%. How much of that the loan did is a matter of judgement. The current account was improving before the Fund's team arrived, and oil from the North Sea had started to flow. My reading is that the money mattered less than the conditions attached to it, which gave foreign holders of pounds a reason to believe the borrowing would come down. The data shows the timing and cannot prove that. It does show the limit of what was achieved. Prices were 7.4% higher than a year earlier in June 1978, the lowest reading since September 1972, and 21.9% higher in May 1980 after a second oil shock.

## Then and Now: In 1985 the Pound Fell Further and No Loan Was Needed

Eight years later the pound fell by more, and nobody called the IMF. Dollars per pound in 1984 and 1985, the Bank of England's rate in the second tab, and the two falls on one scale in the third:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="1990-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the BIS quotes pounds per dollar, so the price of a pound in dollars is its inverse
pound = 1 / rates["United Kingdom"].dropna()
pound_in_marks = (pound * rates["Germany"] * 1.95583).dropna()

fall_in_dollars = pound.loc["1985-02-26"] / pound.loc["1984-01-03"] - 1
fall_in_marks = pound_in_marks.loc["1985-02-26"] / pound_in_marks.loc["1984-01-03"] - 1

policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
policy_rate = policy_rates["United Kingdom"].dropna().loc["1984-01-03":"1985-12-31"]


def around(series, lowest_close, before=250, after=250):
    days = list(series.index)
    position = days.index(lowest_close)
    path = series.iloc[position - before : position + after + 1]
    return pd.Series((path / path.iloc[0] * 100).to_numpy(), index=range(-before, after + 1))


# the pound from 250 trading days before its lowest close to 250 after, first day at 100
paths = pd.DataFrame({"1976": around(pound, "1976-10-28"), "1985": around(pound, "1985-02-26")})

# the yearly figures of the two episodes
inflation = economics.get_inflation_rate(countries="United Kingdom", period="yearly")
import_cover = economics.get_reserves_import_cover(countries="United Kingdom")
borrowing = economics.get_millennium_of_macroeconomic_data(series="Public Sector Net Lending(+)/Borrowing(-) (as a % of nominal GDP)")

pound = pound.loc["1984-01-03":"1985-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="imf-then-now" src="/assets/data/article-charts.json" label="US dollars per pound and the Bank of England's policy rate in 1984 and 1985, and the pound around its lows of October 1976 and February 1985" code=code_then_now mcp="What was the daily BIS exchange rate of the United Kingdom against the US dollar from 3 January 1984 to 31 December 1985 expressed as dollars per pound, on which day was it lowest, by how much did it change between 3 January 1984 and 26 February 1985, and on which days did the central bank policy rate of the United Kingdom change in the daily BIS data over the same period?" %}

**A pound cost $1.4320 on 3 January 1984 and $1.0385 on 26 February 1985, 27.5% less, against the 22.5% of 1976.**

The Bank of England's rate went from 9.5% to 13.88% between 14 and 28 January 1985. A year after the low the pound stood at 96.9% of its starting level in the third tab. In 1976 it was at 85.7% a year after the low.

The reserves were as thin as in 1976: at the end of 1984 they covered 0.99 months of imports, against 0.96. The public finances and prices were in a different state. The public sector borrowed 2.6% of GDP in 1985 instead of 5.9%, and prices rose 6.1% instead of 16.6%. The fall itself was mostly the dollar's doing: against the D-mark the pound lost 8.4% over those fourteen months, where it had lost 29.1% in 1976. Britain had also been [a net exporter of oil](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1982/north-sea-oil-and-gas-costs-and-benefits.pdf){:target="_blank"} since 1981.

So a falling currency and thin reserves did not send a country to the Fund on their own. In 1976 they came together with a deficit that had to be financed every week and with pounds abroad that could be sold at once, the same mix of short-term claims and small reserves that undid [Mexico's peso in 1994](/articles/tequila-crisis-1994). For a currency under pressure I would therefore first look at its rate against more than one currency, which shows whether the country or the dollar is moving, and at public borrowing next to the inflation gap with trading partners. Next to that, I would set the reserves against what foreigners can withdraw at short notice, because months of imports gave the same answer for 1976 and for 1984.


### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for public spending, receipts and borrowing, the current account, the oil price and the yearly nominal and real dollar rate, 1970 to 1985; the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, 1972 to 1985; the OECD's monthly consumer price index and long-term interest rate, 1970 to 1982; yearly inflation from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025); and the World Bank's total reserves, which come from the IMF's International Financial Statistics, 1970 to 1984.

**How the series is built:** the exchange rate is one quote per trading day. The policy rate is Bank Rate until October 1972 and Minimum Lending Rate after that, on the days the source shows a new rate. Public borrowing is net borrowing of the whole public sector in a calendar year, which is smaller than the borrowing requirement of a financial year that the Treasury and the Fund negotiated about. Reserves are the end-of-year total including gold, and they include borrowed money.

**What I did to it:** I took the inverse of the BIS series to get dollars per pound, multiplied the pound by the German series and by 1.95583 to get D-marks per pound, calculated monthly inflation as the change of the index on the same month a year earlier, rebased the yearly nominal and real rate to 1972 and converted the reserves from millions of dollars to dollars. For the comparison of 1976 and 1985 each line is the pound divided by its close 250 trading days before its lowest close.

**Limits:** yearly figures cannot show the weeks in which the decisions were taken, and the reserves of one day a year hide what the Bank of England spent and borrowed in between. The amounts of the loans, the dates of the announcements and the spending cuts come from the sources linked in the text and are not in the datasets. The IMF's own table of lending shows a larger amount drawn than the Treasury's 1,640 million, and I have used the Treasury's figure, which the Bank of England's record of the three drawings of 1977 supports. The series show when things moved. Why they moved is the reading of those sources and mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Kathleen Burk and Alec Cairncross, "[Goodbye, Great Britain: The 1976 IMF Crisis](https://yalebooks.yale.edu/book/9780300057287/goodbye-great-britain/){:target="_blank"}" (Yale University Press, 1992), the standard account of the negotiations. Alain Naef, "[The 1976 IMF Crisis](https://doi.org/10.1017/9781108878333.014){:target="_blank"}", chapter 13 of An Exchange Rate History of the United Kingdom, 1945-1992 (Cambridge University Press, 2022, open access), on what the Bank of England did in the currency market day by day. Douglas Wass, "[Decline to Fall: The Making of British Macro-economic Policy and the 1976 IMF Crisis](https://academic.oup.com/book/5248){:target="_blank"}" (Oxford University Press, 2008), by the senior Treasury official of the time.

{% include ft-charts-script.html %}
