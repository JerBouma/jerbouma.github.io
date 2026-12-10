---
title: "Dash for Cash 2020: Treasury Yields Up 0.64 Points"
seo_title: "Dash for Cash March 2020 Explained: Treasuries Sold With Shares"
date: 2029-01-23 15:00:00 +0100
last_modified_at: 2029-01-23
permalink: /articles/dash-for-cash-march-2020
excerpt: "Between 9 and 18 March 2020 the 10-year US Treasury yield rose 0.64 percentage points, to 1.18% from 0.54%, while the S&P 500 lost 12.7%. The bond that investors hold for a fall in shares fell with them."
description: "The dash for cash of March 2020 explained: the 10-year Treasury yield rose 0.64 points while shares lost 12.7%, and the Fed added $586 billion in one week."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Treasuries are the asset investors hold for the days on which shares fall. For seven trading days in March 2020 they fell together, because everyone needed dollars at the same time."
key_points:
  - "The 10-year Treasury yield rose 0.64 percentage points in the seven trading days to 18 March 2020, to 1.18% from 0.54%, while the S&P 500 lost 12.7%."
  - "A fund of Treasuries of 20 years and longer lost 15.7% over those days, the 10-year real yield rose 1.19 points in nine trading days and the dollar rose against 65 of 66 currencies."
  - "The selling ended when the Federal Reserve bought without a limit: its balance sheet grew $586 billion in the week to 25 March 2020 and $2.93 trillion by 10 June."
cover:
  image: /assets/images/articles/dash-for-cash-march-2020/cover.jpg
  alt: "A woman in a dark coat walks alone along a grey stone wall on a narrow street in New York's Financial District, with parked cars and no other people in sight."
  credit: "Solitude, a street in New York's Financial District on 29 March 2020, photo by Billie Grace Ward, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Solitude_(50073346382).jpg"
  position: "50% 50%"
  creator: "Billie Grace Ward"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

On Wednesday 18 March 2020 the yield on 10-year US Treasury bonds closed at 1.18%. On 9 March, seven trading days earlier, it had been 0.54%, the lowest in the Treasury's daily series up to that day, and over those seven days the S&P 500 lost 12.7%.

Why did the safest bond in the world fall in price in the middle of a sell-off in shares? In those days investors needed dollars in a bank account more than they needed a safe asset, and Treasuries were what they could sell. The Financial Stability Board later called it the 'dash for cash'. It matters because a Treasury is held as the asset that gains when shares lose, and that holds only as long as its holders don't all need cash in the same week. I follow the episode with the daily yields of the U.S. Department of the Treasury from 1990 to June 2025, the closing prices of the S&P 500 and of eight funds, the Federal Reserve's weekly balance sheet and the exchange rates of the Bank for International Settlements, and compare it with the rise in yields of April 2025.

## The 10-Year Yield Rose 0.64 Points While Shares Lost 12.7%

The first three weeks went the way a portfolio manager expects. Between its record close of 19 February and 9 March 2020 the S&P 500 lost 18.9%, and the 10-year yield fell 1.02 percentage points over the same days. On 3 March the Federal Reserve [lowered](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200303a.htm){:target="_blank"} its target range by half a point between two meetings and wrote that "the coronavirus poses evolving risks to economic activity". The 30-year yield closed below 1% on 9 March, at 0.99%, for the only time in the series. After that day yields and shares parted from their usual pattern:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome, Toolkit

fixedincome = FixedIncome(start_date="2020-02-03", end_date="2020-04-30")

# the par yields the Treasury publishes each day
treasury = fixedincome.get_treasury_rates()
treasury.index = treasury.index.astype(str)
yields = treasury[["10 Year", "30 Year"]]

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-02-03", end_date="2020-04-30", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"]
close.index = close.index.astype(str)

# between the low of the 10-year yield on 9 March and its high on 18 March 2020
rise = yields.loc["2020-03-18"] - yields.loc["2020-03-09"]
shares = close.loc["2020-03-18"] / close.loc["2020-03-09"] - 1
```
{% endcapture %}
{% include ft-chart.html id="dfc-yields" src="/assets/data/article-charts.json" label="10-year and 30-year US Treasury yields and the S&P 500, February to April 2020" code=code_yields mcp="What were the 10-year and 30-year US Treasury par yields on each day from 3 February 2020 to 30 April 2020, how much did each of them rise between 9 March 2020 and 18 March 2020, and how much did the S&P 500 (^GSPC) change between its closes of 9 March 2020 and 18 March 2020?" %}

**The 10-year yield went from 0.54% on 9 March to 1.18% on 18 March 2020, a rise of 0.64 percentage points in seven trading days, while the S&P 500 lost 12.7%.** The 30-year yield rose 0.78 points over those days, to 1.77%.

A rise in yields is a fall in price, so the holder of a long Treasury lost money on both sides of the portfolio. The largest single day was Tuesday 17 March, when the 10-year yield rose 0.29 points, its largest rise in a day since 8 March 1996. Two days earlier, on a Sunday, the Federal Reserve had cut its rate to zero. Yields fell on the Monday and then rose 0.45 points in two days.

## On 35 of 50 Such Days the Yield Had Fallen

How unusual is it for yields to rise in a sell-off of that size? I took every trading day from 1990 to June 2025 on which the S&P 500 closed 10% or more below its close of seven trading days earlier, and looked at what the 10-year yield did over the same seven days. There are 50 of them, in 1998, 2001, 2002, 2008, 2009, 2011, 2015, 2018, 2020, 2022 and 2025. Each bar is one of those days, with the rises of March 2020 standing above the rest:

{% capture code_windows %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import FixedIncome, Toolkit

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2025-06-30")

ten_year = fixedincome.get_treasury_rates()["10 Year"].dropna()
ten_year.index = ten_year.index.astype(str)

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="1989-12-29", end_date="2025-06-30", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"].dropna()
close.index = close.index.astype(str)

both = pd.DataFrame({"10-year yield": ten_year, "S&P 500": close}).dropna()

# the change of each over seven trading days
windows = pd.DataFrame({"S&P 500": both["S&P 500"].pct_change(7), "10-year yield": both["10-year yield"].diff(7)}).dropna()

# the days on which the S&P 500 had lost 10% or more
falls = windows[windows["S&P 500"] <= -0.10]
yield_fell = (falls["10-year yield"] < 0).sum()
median_change = falls["10-year yield"].median()
```
{% endcapture %}
{% include ft-chart.html id="dfc-windows" src="/assets/data/article-charts.json" label="Change of the 10-year US Treasury yield over seven trading days on each day from 1990 to June 2025 on which the S&P 500 had lost 10 percent or more over those seven days" code=code_windows mcp="On which trading days between 1990 and 30 June 2025 did the S&P 500 (^GSPC) close 10 percent or more below its close of seven trading days earlier, and how much did the 10-year US Treasury par yield change over the same seven trading days on each of those days?" %}

**On 35 of the 50 days the 10-year yield had fallen, and the median change was a fall of 0.15 points.** That is the pattern of August 1998, September 2001 and August 2011, when money that left shares went into Treasuries.

The yield had risen on 14 of the days, and four of them are in March 2020. The rise of 0.64 points to 18 March is the largest of all 50. Two others come to 0.51 points, on 16 October 2008 and on 13 June 2022.

In June 2022 the bond market was pricing faster rate rises against inflation, which is a reason for both shares and bonds to fall. In March 2020 the central bank had cut its rate to zero three days before, so the usual reason for a higher yield was missing. For the 30-year yield the gap is wider, with 0.78 points to 18 March 2020 against 0.33 points on any of the other days.

## The Real Yield Rose 1.19 Points and Bills Went to Zero

A 10-year yield can be split into the real yield, which is what inflation-protected Treasuries pay on top of inflation, and the inflation at which both bonds pay the same. If investors had sold because they expected more inflation, the second part would have risen. The split through the spring of 2020, and the shortest Treasury bill next to the longest bond in the second tab:

{% capture code_real %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="2020-02-03", end_date="2020-04-30")

treasury = fixedincome.get_treasury_rates()
treasury.index = treasury.index.astype(str)

economics = Economics(start_date="2020-02-03", end_date="2020-04-30")

# the 10-year yield of inflation-protected Treasuries
real = economics.get_real_yield_curve(countries="United States")["United States"]["10Y"]
real.index = real.index.astype(str)

split = pd.DataFrame({"Nominal": treasury["10 Year"], "Real": real}).dropna()
split["Nominal minus real"] = split["Nominal"] - split["Real"]

# from the low of the real yield on 6 March to its high on 19 March 2020, in points
change = split.loc["2020-03-19"] - split.loc["2020-03-06"]

# the 1-month bill against the 10-year note and the 30-year bond
bills_and_bonds = treasury[["1 Month", "10 Year", "30 Year"]]
```
{% endcapture %}
{% include ft-chart.html id="dfc-real" src="/assets/data/article-charts.json" label="The 10-year real yield and the inflation priced into US Treasuries, and the yields of the 1-month bill, the 10-year note and the 30-year bond, February to April 2020" code=code_real mcp="What were the 10-year real yield of US Treasury Inflation-Protected Securities and the 10-year US Treasury par yield on each day from 3 February 2020 to 30 April 2020, how much did each change between 6 March 2020 and 19 March 2020, and what was the 1-month US Treasury par yield on 9 March, 18 March and 25 March 2020?" %}

**The 10-year real yield went from -0.57% on 6 March to 0.62% on 19 March 2020, a rise of 1.19 points in nine trading days and the largest over that span since the series starts in 2003.** The nominal yield rose 0.38 points between those two days.

The inflation priced into the two bonds therefore fell, from 1.31% to 0.50%, the lowest since January 2009. So nobody sold Treasuries in March 2020 out of worry about inflation. The bond that protects against it was sold harder than the one that doesn't.

The second tab shows where the money went. The yield on a 1-month Treasury bill fell from 0.57% on 9 March to 0.04% on 18 March, and to 0.00% on 25 March. A bill that matures within a month is nearly cash, and investors paid a price for it that left no yield at all, while they sold the 30-year bond of the same government. The credit of the United States was the same on both. What they got rid of was maturity, and the less a security traded, the more they had to give up to sell it.

## Long Treasuries Lost 15.7%, More Than Shares

Who needed the cash? Companies drew on their credit lines and investors took money out of funds, which then had to sell what they could sell. The [review of the Financial Stability Board](https://www.fsb.org/2020/11/holistic-review-of-the-march-market-turmoil/){:target="_blank"} describes a first phase in which investors bought safe assets and a second one in mid-March in which they "sold risky as well as relatively safe assets in an attempt to obtain cash or cash-like instruments". The change in price of the S&P 500 and of eight funds between 9 and 18 March 2020, and of 16 currencies against the dollar in the second tab:

{% capture code_assets %}
```python
# pip install financetoolkit
from financetoolkit import Economics, Toolkit

funds = ["TLT", "IEF", "TIP", "LQD", "HYG", "MUB", "GLD", "BIL", "^GSPC"]

toolkit = Toolkit(funds, api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-02-03", end_date="2020-04-30", benchmark_ticker=None)

prices = toolkit.get_historical_data()["Close"]
prices.index = prices.index.astype(str)

# the change in closing price between 9 and 18 March 2020
change = (prices.loc["2020-03-18"] / prices.loc["2020-03-09"] - 1).sort_values()

economics = Economics(start_date="2020-03-02", end_date="2020-03-31")

# the BIS gives each currency per US dollar, one rate per day
rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
rates = rates.dropna(axis=1, how="all").ffill()

# the change in the value of each currency in dollars over the same days
in_dollars = (rates.loc["2020-03-09"] / rates.loc["2020-03-18"] - 1).sort_values()
```
{% endcapture %}
{% include ft-chart.html id="dfc-assets" src="/assets/data/article-charts.json" label="Change in the price of the S&P 500 and of eight funds of Treasuries, corporate bonds, municipal bonds, gold and Treasury bills between 9 and 18 March 2020, and the change of 16 currencies against the US dollar" code=code_assets mcp="How much did the closing prices of TLT, IEF, TIP, LQD, HYG, MUB, GLD, BIL and the S&P 500 (^GSPC) change between 9 March 2020 and 18 March 2020, and according to the BIS daily exchange rates how much did the Mexican peso, the Norwegian krone, the Australian dollar, the pound and the euro lose against the US dollar over the same days?" %}

**A fund of Treasuries of 20 years and longer lost 15.7% between 9 and 18 March 2020, against 12.7% for the S&P 500.** A fund of investment-grade corporate bonds lost 15.6%, one of municipal bonds 11.6% and one that holds gold 10.8%. The fund of Treasury bills gained 0.1%.

Gold and long Treasuries had gained in the three weeks before, by 4.0% and 17.7%. That made them the holdings an investor could sell at a profit to cover losses elsewhere.

The cash that was wanted was dollars. Of the 66 currencies in the data that moved against the dollar over those seven days, 65 fell. The Mexican peso lost 11.4%, the Norwegian krone 11.2% and the pound 9.5%. Central banks outside the United States sold Treasuries to get dollars for their own banks and companies, and [Lorie Logan](https://www.newyorkfed.org/newsevents/speeches/2020/log201023){:target="_blank"} of the New York Fed later said that foreign official accounts "were also large net sellers". It is the same need that [emptied Mexico's reserves in 1994](/articles/tequila-crisis-1994), this time in dozens of countries at once.

Other sellers were closer to home. According to Logan, net sales of Treasuries by domestic mutual funds "totaled almost $200 billion in the first quarter". Economists at the Bank for International Settlements [pointed](https://www.bis.org/publ/bisbull02.htm){:target="_blank"} to "forced selling of treasury securities by investors who had attempted to exploit small yield differences", hedge funds that held Treasuries with borrowed money against futures. All of it had to pass through the dealers, the banks that buy from one investor and sell to another, and they could not hold that much. The prices here show what was sold and can't show who sold how much.

## The Fed Added $586 Billion in One Week

The rate cuts did not stop it, as the yields of 17 and 18 March show. On [15 March](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200315a.htm){:target="_blank"} the Federal Reserve lowered its target range to 0% to 0.25% and said it would add "at least $500 billion" of Treasuries and at least $200 billion of mortgage-backed securities. On [23 March](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200323a.htm){:target="_blank"} it dropped the amounts and promised to buy "in the amounts needed to support smooth market functioning". For that week the New York Fed [planned](https://www.newyorkfed.org/markets/opolicy/operating_policy_200323){:target="_blank"} about $75 billion of Treasuries and $50 billion of mortgage-backed securities on every business day. The Federal Reserve's total assets through 2019 and 2020, their change per week in the second tab and the policy rate in the third:

{% capture code_fed %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2002-12-01", end_date="2025-06-30")

# total assets of the Federal Reserve each Wednesday, in millions of dollars
assets = economics.get_central_bank_balance_sheet(countries="United States", period="weekly")["United States"]
assets = assets * 1_000_000

# the change from the week before, and the largest in the series
weekly_change = assets.diff()
largest = weekly_change.nlargest(5)

# the midpoint of the target range for the federal funds rate
policy_rate = economics.get_central_bank_policy_rate(period="daily")["United States"]
policy_rate.index = policy_rate.index.astype(str)
policy_rate = policy_rate.loc["2019-01-02":"2020-12-31"]
```
{% endcapture %}
{% include ft-chart.html id="dfc-fed" src="/assets/data/article-charts.json" label="Total assets of the Federal Reserve, their weekly change and the policy rate, 2019 and 2020" code=code_fed mcp="What were the weekly total assets of the Federal Reserve from January 2019 to December 2020, in which weeks between December 2002 and June 2025 did they rise the most from the week before, and on which days in March 2020 did the BIS policy rate of the United States change?" %}

**In the week to 25 March 2020 the Federal Reserve's total assets grew by $586 billion, the largest weekly rise in the series from December 2002 to June 2025.** The week after added $557 billion. The largest week of 2008, the one to 1 October, came to $292 billion.

Total assets went from $4.24 trillion on 4 March to $7.17 trillion on 10 June 2020, which is $2.93 trillion more in 14 weeks. Logan put the purchases from March to June at "around $1.6 trillion of Treasuries and $700 billion of agency MBS". The rest was loans to banks and dealers and dollars lent to other central banks, so that those did not have to sell Treasuries to get them.

The yields turned once the buyer had no limit. The 10-year yield was back at 0.76% on 23 March and ended April at 0.64%, and the 10-year real yield was negative again on 23 March. A central bank usually buys bonds to push yields down and help the economy. In March 2020 it bought them because the market in which every other dollar asset is priced had stopped working, and it stood in for the dealers. That is my reading of the order of events. The balance sheet shows how much was bought and when, and can't show what yields would have done without it.

## Then and Now: In April 2025 the Dollar Fell With the Bonds

Five years later yields rose again after a fall in shares. On 2 April 2025 the United States announced tariffs on imports from nearly every country, and by 8 April the S&P 500 had lost 12.1%. The 10-year yield first fell, to 4.01% on 4 April, and then rose while shares were at their low. The change of the 10-year yield after its low in both years, and the dollar against the euro in the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="2020-01-02", end_date="2025-06-30")

ten_year = fixedincome.get_treasury_rates()["10 Year"].dropna()
ten_year.index = ten_year.index.astype(str)

economics = Economics(start_date="2020-01-02", end_date="2025-06-30")

# euros per US dollar, on the days the Treasury market was open
euro = economics.get_exchange_rates(period="daily")["Euro Area"]
euro.index = euro.index.astype(str)
euro = euro.ffill().reindex(ten_year.index).ffill()


def since(series: pd.Series, start: str) -> pd.Series:
    """A series over the 20 trading days after start."""
    position = series.index.get_loc(start)
    return series.iloc[position : position + 21].reset_index(drop=True)


# day 0 is the day of the low of the 10-year yield
yield_change = pd.DataFrame({"From 9 March 2020": since(ten_year, "2020-03-09"), "From 4 April 2025": since(ten_year, "2025-04-04")})
yield_change = yield_change - yield_change.iloc[0]

dollar = pd.DataFrame({"From 9 March 2020": since(euro, "2020-03-09"), "From 4 April 2025": since(euro, "2025-04-04")})
dollar = dollar / dollar.iloc[0] * 100
```
{% endcapture %}
{% include ft-chart.html id="dfc-then-now" src="/assets/data/article-charts.json" label="Change of the 10-year US Treasury yield over the 20 trading days after 9 March 2020 and after 4 April 2025, and the US dollar in euros over the same days" code=code_then_now mcp="How much did the 10-year US Treasury par yield rise between 9 March 2020 and 18 March 2020 and between 4 April 2025 and 11 April 2025, and according to the BIS daily exchange rates how much did the US dollar change against the euro over each of those two periods?" %}

**Between 4 and 11 April 2025 the 10-year yield rose 0.47 points, to 4.48% from 4.01%, and the dollar lost 2.5% against the euro.** Over the seven days of March 2020 the dollar had gained 4.8% against the euro.

It was the largest rise of the yield over five trading days since June 2022, and at first sight it looks like March 2020. The series from the earlier sections say otherwise. The 1-month bill stood at 4.36% on 4 April and at 4.37% on 11 April, so nobody was paying up for cash. The inflation priced into the 10-year yield went from 2.18% to 2.20%, and nearly all of the rise was in the real yield. And a dollar that falls together with Treasuries means the sellers did not keep the dollars they got. In 2020 investors sold Treasuries to hold dollars. In 2025 the money left dollar assets.

The Federal Reserve bought nothing in those weeks. Its total assets stayed at $6.73 trillion between 9 and 16 April 2025, and on [7 May](https://www.federalreserve.gov/newsevents/pressreleases/monetary20250507a.htm){:target="_blank"} it kept its target range at 4.25% to 4.5%. On 9 April the United States suspended most of the higher tariffs for 90 days, and the 10-year yield was back at 4.17% on 30 April.

I take from the two episodes that a rising Treasury yield in a sell-off needs a second look before it gets a name. I would put three series next to it: the yield on the shortest bill, the dollar against the other large currencies and the real yield. When bills go to zero and the dollar rises, investors are short of cash and the central bank can end it by buying, as it did in March 2020. When bills stay where they are and the dollar falls, the holders want less of the country's debt, and a central bank buying bonds does not solve that. The comparison has a limit: in April 2025 the 10-year yield moved 0.47 points from a level of 4%, and in March 2020 it more than doubled from 0.54%, so the two markets did not start from the same place.

### Data and method

**Source:** the daily par yield curve rates of the U.S. Department of the Treasury, 1990 to June 2025, and its daily par real yield curve rates of Treasury Inflation-Protected Securities, 2003 to 2025; the daily closes of the S&P 500 and the closing prices of eight exchange-traded funds via FinancialModelingPrep; the Federal Reserve's weekly H.4.1 release, December 2002 to June 2025; and the daily bilateral exchange rates and central bank policy rates of the Bank for International Settlements.

**How the series is built:** the Treasury derives a par yield for each maturity from the closing prices of its most recently auctioned securities. The real yield is the same kind of par yield for inflation-protected Treasuries. Total assets are those of all Federal Reserve Banks on Wednesday of each week. The exchange rates are one reference rate per day in national currency per US dollar, and the policy rate is the midpoint of the target range for the federal funds rate.

**What I did to it:** I took 9 March 2020 as the start because it is the day of the low of 0.54%, and counted seven trading days to the high of 18 March. I calculated changes in yields in percentage points and subtracted the real from the nominal yield. For every trading day since 1990 I took the change of the S&P 500 and of the 10-year yield over seven trading days and kept the days with a fall in shares of 10% or more. Fund prices are closing prices without interest or dividends. I inverted the exchange rates to the value of each currency in dollars, filled days without a quote with the last rate and left out currencies that did not move against the dollar. Total assets are converted from millions of dollars to dollars.

**Limits:** daily closing values hide the moves within a day, and in March 2020 those were large. The 50 days with a fall in shares of 10% overlap, so they stand for about a dozen sell-offs and not for 50 separate ones. Bond funds closed below the value of their holdings in those days, which makes their falls larger than those of the bonds. The nominal minus the real yield mixes expected inflation with the lower liquidity of inflation-protected Treasuries. The prices and yields show what was sold and when, and the names of the sellers come from the sources I quote.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Fixed income docs](/projects/financetoolkit/docs/fixedincome), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Financial Stability Board, "[Holistic Review of the March Market Turmoil](https://www.fsb.org/2020/11/holistic-review-of-the-march-market-turmoil/){:target="_blank"}" (17 November 2020), which describes the phases of the episode across markets and countries. Darrell Duffie, "[Still the World's Safe Haven? Redesigning the U.S. Treasury Market After the COVID-19 Crisis](https://www.brookings.edu/articles/still-the-worlds-safe-haven/){:target="_blank"}" (Hutchins Center Working Paper 62, Brookings, June 2020), on why dealers could not absorb the selling and what central clearing would change. Andreas Schrimpf, Hyun Song Shin and Vladyslav Sushko, "[Leverage and margin spirals in fixed income markets during the Covid-19 crisis](https://www.bis.org/publ/bisbull02.htm){:target="_blank"}" (BIS Bulletin 2, 2 April 2020), on the leveraged positions in Treasuries that were unwound.

{% include ft-charts-script.html %}
