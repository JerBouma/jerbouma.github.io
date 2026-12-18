---
title: "The 1976 IMF Crisis: Why Britain Asked for a Loan"
seo_title: "1976 IMF Crisis: Why the UK Borrowed $3.9 Billion"
date: 2028-07-04 15:00:00 +0200
last_modified_at: 2028-07-04
permalink: /articles/imf-crisis-1976
excerpt: "In the autumn of 1976 Britain ran out of ways to defend the pound and asked the International Monetary Fund for a loan."
description: "The 1976 IMF crisis in the UK: inflation of 24.2% in 1975, a pound that fell 22.5% to $1.5686, a lending rate of 15% and a $3.9 billion loan from the IMF."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1976 Britain, a rich country with its own currency, went to the International Monetary Fund for the largest loan the Fund had been asked for up to then. How did it come to that?"
cover:
  image: /assets/images/articles/imf-crisis-1976/cover.jpg
  alt: "Black and white photograph of James Callaghan in a pinstripe suit and heavy glasses speaking behind a row of microphones at a press conference, gesturing with both hands."
  credit: "Prime Minister James Callaghan at a press conference after the European Council in The Hague, 30 November 1976, photo by Bert Verhoeff for Anefo, Nationaal Archief, CC0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Persconferentie_na_afloop_Overleg_van_de_9_,_Den_Haag_Callaghan_(oa_met_Enge,_Bestanddeelnr_928-9157.jpg"
  position: "60% 30%"
  creator: "Bert Verhoeff / Anefo"
  license: "https://creativecommons.org/publicdomain/zero/1.0/"
---

In the spring of 1976 Britain had just been through a year in which prices rose faster than in any year since the First World War. The Labour government and the unions had agreed a flat limit on pay rises the summer before to slow them down, and in March Harold Wilson unexpectedly stepped down as Prime Minister. James Callaghan took over, with Denis Healey staying on as Chancellor of the Exchequer. By the end of the year the two of them were negotiating with the International Monetary Fund over how much the British state was allowed to spend.

A country that borrows in its own currency can always print the money to pay its own citizens. It cannot print the dollars that foreigners ask for when they want out, and that is where Britain got stuck. To see how, I follow the episode from 1970 to 1982 through prices, public borrowing, the pound, interest rates and the country's reserves.

## Prices Ran Away After the Oil Shock

The trouble started with prices. In late 1973, during the war between Israel and its Arab neighbours, the oil producers cut supply, and the price of a barrel more than tripled within a year. Every rich country paid that bill, but in Britain prices were already rising fast before it arrived, and afterwards they rose faster than in America or Germany:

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

**Over 1975 prices in Britain rose by about a quarter.** Wages followed them up under agreements that tied pay to the cost of living, and higher pay pushed prices up again. That is the usual account of the time, and the price series can only show the result of it. The flat pay limit of the summer of 1975 slowed the rise for a while, until it picked up again in 1977.

For a currency the gap with other countries matters more than the level. If British prices rise fifteen percentage points faster than American ones, British goods become that much dearer abroad, unless the pound falls by about as much.

## The Government Spent More Than It Raised

The government's own accounts went the same way. Public spending grew quickly in the first half of the 1970s, and taxes did not keep up:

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

**The public sector borrowed about 6% of national income a year in 1975 and 1976.** Much of that money had to come from selling government bonds, at a time when prices rose faster than any of those bonds paid in interest.

The country's borrowing from the rest of the world tells a different story from the one I expected. The current account, which measures what Britain earned abroad against what it spent there, had its worst year in 1974, when the oil bill arrived, and it was getting smaller by 1976. So the pressure on the pound came less from new borrowing abroad and more from pounds that foreigners already held. Central banks around the world, among them those of the oil-exporting countries, kept part of their reserves in London as 'sterling balances', and they could sell those at any moment. In 1976 many of them did.[^balances]

## Foreigners Sold Their Pounds

The pound had floated freely since 1972 and lost some ground in most years, but in 1976 it fell at a different speed:

{% capture code_pound %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1965-01-01", end_date="2025-12-31")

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

# where it stands: the close of each month from 1972 to December 2025
month_end = pound.groupby(pound.index.str[:7]).last().loc["1972-01":"2025-12"]

pound = pound.loc["1972-01-03":"1980-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="imf-pound" src="/assets/data/article-charts.json" label="US dollars per pound, daily from 1972 to 1980, the yearly nominal and real rate from 1970 to 1982, and the close of each month from 1972 to 2025" code=code_pound mcp="What was the daily BIS exchange rate of the United Kingdom against the US dollar from 3 January 1972 to 31 December 1980 expressed as dollars per pound, on which day was it lowest, by how much did it change between 31 December 1975 and 28 October 1976, and what were the yearly nominal and real dollar exchange rates of the pound in the Bank of England's millennium of macroeconomic data from 1970 to 1982, and what was the close of each month from January 1972 to December 2025, including 31 December 2025?" %}

The fall came in steps. Early in March the pound dropped below two dollars for the first time, and the selling did not stop. In June Healey announced a short-term credit from the central banks of the other large economies.[^june] It had to be repaid by the end of the year, and the only place left to refinance it was the IMF.

The last step came in the autumn. At the end of September, with the pound falling again, Healey turned back at Heathrow Airport instead of flying to the annual meeting of the IMF, and the next day the government announced that it would ask the Fund for a loan.[^heathrow] Late in October a newspaper reported that the Fund thought the pound should fall further, and the pound had its worst day of the year.[^october]

**By its low at the end of October a pound bought more than a fifth fewer dollars than at the start of the year.** Taken over a longer stretch, that looks less dramatic. Once the difference between British and American inflation is taken out, the pound of 1976 was hardly cheaper than that of 1972. Most of the fall made up for prices that had already risen, and the pound covered four years of that in ten months.

The pound was back above two dollars at times, around 1980 and again in 2007, before the financial crisis. It never stayed there. At the end of December 2025 a pound cost $1.35, less than at its low of October 1976.

## The Bank of England Raised Its Rate to a Record

With few reserves left to defend the currency, the Bank of England had one tool left, its Minimum Lending Rate, the rate at which it lent to the money market. From the spring it pushed that rate up, and the cost of long-term borrowing followed:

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

**In October 1976 the Bank of England's rate reached 15%, a record at the time.** Bond yields went up with it. Over the summer investors had stopped buying new government bonds, and a government that borrows that much needs them every week.

The other part of the price was spending. At his party's conference in Blackpool, on the day Healey turned back, Callaghan told a Labour audience that spending its way out of a recession no longer worked: "I tell you in all candour that that option no longer exists."[^callaghan] In December Healey told the House of Commons what had been agreed with the Fund: cuts in public spending over the next two years, the sale of part of the government's shares in British Petroleum and limits on public borrowing and on the growth of credit.[^cuts]

## The Money Came Back Once the Loan Was Signed

What happened to the reserves next was faster than anyone in the negotiations had assumed:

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

**At the end of 1976 the reserves paid for less than a month of imports, and a year later they were almost four times as large.** The Fund approved the loan in the first days of 1977. Once it was in place the selling stopped and money flowed back into London, so the reserves grew by far more than Britain had borrowed. In October 1977 Healey told Parliament that the next instalment of the loan would not be needed, with just under half of it drawn.[^standby] By then the Bank of England had cut its rate a long way, and a year later the pound was above two dollars again.

How much of this the loan did is a matter of judgement. The current account was already improving before the Fund's team arrived, and oil from the North Sea had started to flow. My reading is that the money mattered less than the conditions attached to it, which gave foreign holders of pounds a reason to believe the borrowing would come down. The data shows the timing and can't prove that. It does show the limit of what was achieved: inflation fell for a while, and after the second oil shock of 1979 it was above 20% again.

## Then and Now: In 1985 the Pound Fell Further and No Loan Was Needed

Eight years later the pound fell by more, and nobody called the IMF. This time it was mostly the dollar that moved. Helped by high American interest rates, it rose against almost every large currency in the first half of the 1980s, until early 1985. The pound was caught up in that rise:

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

**In early 1985 a pound cost little more than a dollar, a deeper fall than that of 1976.** The Bank of England raised its rate sharply in January, and within a year the pound had made up most of the loss, which it had not done after 1976.

The reserves were about as thin as in 1976, but the rest had changed. The public sector borrowed less than half as much, inflation was about a third of what it had been, and Britain had become an exporter of oil. Against the D-mark the pound fell far less, so this was a strong dollar more than a weak Britain.

So a falling currency and thin reserves did not send a country to the Fund on their own. In 1976 they came together with a deficit that had to be financed every week and with pounds abroad that could be sold at once, the same mix of short-term claims and small reserves that undid [Mexico's peso in 1994](/articles/tequila-crisis-1994). For a currency under pressure I would therefore first look at its rate against more than one currency, which shows whether the country or the dollar is moving, and next at public borrowing and the inflation gap with trading partners. Next to that, I would set the reserves against what foreigners can withdraw at short notice, because months of imports gave the same answer for 1976 and for 1984.

[^balances]: [Bank of England, Quarterly Bulletin, March 1977, economic commentary](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1977/economic-commentary-qb-1977-q1.pdf){:target="_blank"}
[^june]: [House of Commons, Denis Healey on sterling, 7 June 1976](https://api.parliament.uk/historic-hansard/commons/1976/jun/07/lb-sterling){:target="_blank"}
[^heathrow]: [OMFIF, When Britain went bust, September 2016](https://www.omfif.org/2016/09/when-britain-went-bust/){:target="_blank"}
[^october]: [Bank of England, Quarterly Bulletin, December 1976, financial review](https://www.bankofengland.co.uk/-/media/boe/files/quarterly-bulletin/1976/financial-review-qb-1976-q4.pdf){:target="_blank"}
[^callaghan]: [James Callaghan, speech to the Labour Party conference, 28 September 1976 (in Meredith, University of Central Lancashire)](https://clok.uclan.ac.uk/id/eprint/11234/5/5974_Meredith.pdf){:target="_blank"}
[^cuts]: [House of Commons, Denis Healey on public expenditure, 15 December 1976](https://api.parliament.uk/historic-hansard/commons/1976/dec/15/public-expenditure){:target="_blank"}
[^standby]: [House of Commons, IMF standby, 26 October 1977](https://api.parliament.uk/historic-hansard/commons/1977/oct/26/imf-standby){:target="_blank"}

### Data and method

**Source:** the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for public spending, receipts and borrowing, the current account, the oil price and the yearly nominal and real dollar rate, 1970 to 1985; the daily US dollar exchange rates and central bank policy rates of the Bank for International Settlements, 1972 to 1985 and, for the last tab of the pound chart, to 31 December 2025; the OECD's monthly consumer price index and long-term interest rate, 1970 to 1982; yearly inflation from the [Global Macro Database](https://www.globalmacrodata.com/){:target="_blank"} (Müller, Xu, Lehbib and Chen, 2025); and the World Bank's total reserves, which come from the IMF's International Financial Statistics, 1970 to 1984.

**How the series is built:** the exchange rate is one quote per trading day. The policy rate is Bank Rate until October 1972 and Minimum Lending Rate after that, on the days the source shows a new rate. Public borrowing is net borrowing of the whole public sector in a calendar year, which is smaller than the borrowing requirement of a financial year that the Treasury and the Fund negotiated about. Reserves are the end-of-year total including gold, and they include borrowed money.

**What I did to it:** I took the inverse of the BIS series to get dollars per pound, multiplied the pound by the German series and by 1.95583 to get D-marks per pound, calculated monthly inflation as the change of the index on the same month a year earlier, rebased the yearly nominal and real rate to 1972 and converted the reserves from millions of dollars to dollars. For the comparison of 1976 and 1985 each line is the pound divided by its close 250 trading days before its lowest close.

**Limits:** yearly figures cannot show the weeks in which the decisions were taken, and the reserves of one day a year hide what the Bank of England spent and borrowed in between. The amounts of the loans, the dates of the announcements and the spending cuts come from the sources in the notes and are not in the datasets. The IMF's own table of lending shows a larger amount drawn than the Treasury's 1,640 million, and I have used the Treasury's figure, which the Bank of England's record of the three drawings of 1977 supports. The series show when things moved. Why they moved is the reading of those sources and mine.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Kathleen Burk and Alec Cairncross, "[Goodbye, Great Britain: The 1976 IMF Crisis](https://yalebooks.yale.edu/book/9780300057287/goodbye-great-britain/){:target="_blank"}" (Yale University Press, 1992), the standard account of the negotiations. Alain Naef, "[The 1976 IMF Crisis](https://doi.org/10.1017/9781108878333.014){:target="_blank"}", chapter 13 of An Exchange Rate History of the United Kingdom, 1945-1992 (Cambridge University Press, 2022, open access), on what the Bank of England did in the currency market day by day. Douglas Wass, "[Decline to Fall: The Making of British Macro-economic Policy and the 1976 IMF Crisis](https://academic.oup.com/book/5248){:target="_blank"}" (Oxford University Press, 2008), by the senior Treasury official of the time.

{% include ft-charts-script.html %}
