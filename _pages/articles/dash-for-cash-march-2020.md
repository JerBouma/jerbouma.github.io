---
title: "Dash for Cash 2020: Treasury Yields Up 0.64 Points"
seo_title: "Dash for Cash March 2020 Explained: Treasuries Sold With Shares"
date: 2033-06-28 15:00:00 +0200
last_modified_at: 2031-02-25
permalink: /articles/dash-for-cash-march-2020
excerpt: "In March 2020, as the pandemic shut down much of the world, investors sold even the safest bonds they had, because what they needed was dollars."
description: "The dash for cash of March 2020 explained: the 10-year Treasury yield rose 0.64 points while shares lost 12.7%, and the Fed added $586 billion in one week."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Treasuries are the asset investors hold for the days on which shares fall. In March 2020 they fell with the shares, and the reason says a lot about how the bond market works."
cover:
  image: /assets/images/articles/dash-for-cash-march-2020/cover.jpg
  alt: "A woman in a dark coat walks alone along a grey stone wall on a narrow street in New York's Financial District, with parked cars and no other people in sight."
  credit: "Solitude, a street in New York's Financial District on 29 March 2020, photo by Billie Grace Ward, CC BY 2.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Solitude_(50073346382).jpg"
  position: "50% 50%"
  creator: "Billie Grace Ward"
  license: "https://creativecommons.org/licenses/by/2.0/"
---

By early March 2020 the new coronavirus had spread well beyond China. Northern Italy was going into lockdown, the World Health Organization was days away from calling the outbreak a pandemic, and share prices had been falling for two weeks. Investors did what they had done in earlier crises: they sold shares and bought US Treasuries, the bonds of the American government. Bond prices rose, and their yield, the interest an investor earns by buying at that price, fell to its lowest level since the Treasury's daily records began in 1990.

Then, in the middle of March, that stopped working. The Financial Stability Board later called what followed the 'dash for cash'. This is the story of those days, of who was selling and why, and of how it ended. The 10-year and 30-year Treasury yields and the S&P 500 through the spring of 2020:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import FixedIncome, Toolkit

fixedincome = FixedIncome(start_date="2020-01-02", end_date="2025-12-31")

# the par yields the Treasury publishes each day
treasury = fixedincome.get_treasury_rates()
treasury.index = treasury.index.astype(str)
yields = treasury.loc["2020-02-03":"2020-04-30", ["10 Year", "30 Year"]]

# the 10-year yield from 2020 to the end of 2025
ten_year_to_2025 = treasury["10 Year"].dropna()

toolkit = Toolkit(["^GSPC"], api_key="FINANCIAL_MODELING_PREP_KEY", start_date="2020-02-03", end_date="2020-04-30", benchmark_ticker=None)

close = toolkit.get_historical_data()["Close"]
close.index = close.index.astype(str)

# between the low of the 10-year yield on 9 March and its high on 18 March 2020
rise = yields.loc["2020-03-18"] - yields.loc["2020-03-09"]
shares = close.loc["2020-03-18"] / close.loc["2020-03-09"] - 1
```
{% endcapture %}
{% include ft-chart.html id="dfc-yields" src="/assets/data/article-charts.json" label="10-year and 30-year US Treasury yields and the S&P 500, February to April 2020" code=code_yields mcp="What were the 10-year and 30-year US Treasury par yields on each day from 3 February 2020 to 30 April 2020, how much did each of them rise between 9 March 2020 and 18 March 2020, how much did the S&P 500 (^GSPC) change between its closes of 9 March 2020 and 18 March 2020, and what were the highest 10-year par yield between 2 January 2020 and 31 December 2025 and the 10-year par yield on 31 December 2025?" %}

**In little more than a week the 10-year yield more than doubled, while shares kept falling.**

A rise in a yield is a fall in the price of the bond, so an investor who held both shares and long Treasuries lost money on both. The timing made it stranger. On Sunday 15 March the Federal Reserve, the American central bank, cut its interest rate to zero, the second cut in two weeks.[^fed15] A lower rate normally pushes bond yields down. Instead, on the Tuesday after, the 10-year yield had its largest rise in a single day since 1996.

The yield stayed below 2% for almost two years after the dash for cash, and in the summer of 2020 it even fell just below the low of March. It climbed quickly from 2022, when inflation came back and the Federal Reserve raised its rate. It came close to 5% in October 2023. At the end of December 2025 it stood at 4.18%, nearly eight times its low of March 2020.

## Usually the Money Runs Into Treasuries

How odd was this? The rise in yields in 2020 took seven trading days. So I looked at every day since 1990 on which the S&P 500 had lost a tenth or more of its value over seven trading days, and at what the 10-year yield did over the same days. Each bar is one of those days:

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

**On about seven in ten of those days the yield had fallen, and the rise of March 2020 is the largest of them all.**

That is the pattern of August 1998, when Russia stopped paying its debts, of the weeks after the attacks of September 2001 and of August 2011, when the rating agency S&P took away the top credit rating of the United States. Each time the money that left shares went into Treasuries, even in 2011, when the credit of the US government itself was in question.

Outside March 2020 the largest rises came in October 2008, a month after the collapse of Lehman Brothers, and in June 2022. In June 2022 inflation was the highest in forty years and the bond market expected the Federal Reserve to raise its rate quickly, which is bad news for shares and bonds at the same time. In March 2020 that reason was missing, since the central bank had just cut its rate to zero.

## Investors Swapped Long Bonds for Bills

If investors had sold Treasuries because they feared inflation, it would show in the price of inflation-protected Treasuries. These pay a fixed yield on top of inflation, called the real yield. The ordinary yield minus the real yield is the rate of inflation at which both kinds of bond pay the same, or the inflation priced into them. The real yield and that inflation, next to the yields of the shortest Treasury bills and the longest bonds:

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

**The bond that protects against inflation was sold even harder than the ordinary one.**

The real yield rose by more than a full percentage point in under two weeks, the biggest such rise since that series begins in 2003. So the inflation priced into the bonds fell, and fear of rising prices can't have been the reason for the selling.

The money went to the shortest bills. A Treasury bill that is repaid within a month is almost cash, and late in March investors accepted a yield of zero on it, while they sold the 30-year bond of the same government. Both carried the credit of the United States. Investors were getting rid of long maturities, and the harder a bond was to sell, the lower the price they had to accept for it.

## Everyone Needed Dollars at the Same Time

Who needed the cash? Companies drew on their bank credit lines, and savers took money out of investment funds, which then had to sell what they could. The Financial Stability Board describes a first phase in which investors bought safe assets and a second one, in mid-March, in which they "sold risky as well as relatively safe assets in an attempt to obtain cash or cash-like instruments".[^fsb] The prices of shares and of eight funds over the week of the rise in yields, and the currencies of other countries against the dollar:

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

**Long Treasuries fell further than shares that week, and nearly every other currency lost value against the dollar.**

Gold fell too, as did the bonds of companies and of American cities. Gold and long Treasuries had both gained in the weeks before, which made them the easiest holdings to sell at a profit to cover losses elsewhere.

Most of all, the world needed dollars. Banks and companies in many countries had borrowed in dollars, and to help them, central banks outside the United States sold the Treasuries they held in their reserves. Lorie Logan of the New York Fed later said that foreign official accounts, meaning central banks and governments abroad, "were also large net sellers", and that American investment funds sold almost $200 billion of Treasuries in the first quarter.[^logan] It is the same need for dollars that [emptied Mexico's reserves in 1994](/articles/tequila-crisis-1994), this time in dozens of countries at once.

Hedge funds were selling as well. Economists at the Bank for International Settlements pointed to "forced selling of treasury securities by investors who had attempted to exploit small yield differences". These funds had bought Treasuries with borrowed money and sold futures against them, and they had to close both positions when prices moved against them.[^bis] All of it had to pass through the dealers, the large banks that buy from one investor and sell to another, and they could not take on that much. The prices show what was sold and when, and the names of the sellers come from the reports quoted here.

## The Federal Reserve Became the Buyer

The cut to zero on 15 March came with a promise to buy hundreds of billions of dollars of Treasuries, and the yields of the days after show it was not enough. On Monday 23 March the Federal Reserve dropped the fixed amounts and said it would buy "in the amounts needed to support smooth market functioning".[^fed23] The Federal Reserve's balance sheet and its policy rate through 2019 and 2020:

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

**In one week in late March 2020 the balance sheet of the Federal Reserve grew by twice as much as in any week of the financial crisis of 2008.**

By June it had added almost $3 trillion. Most of it was Treasuries and mortgage bonds, and the rest was loans to banks and dealers and dollars lent to other central banks, so that they no longer had to sell Treasuries to get them. By the day the limit was dropped the 10-year yield was back below 1%, and by the end of April it was close to its low again.

A central bank usually buys bonds to push interest rates down and help the economy. In March 2020 it bought them because the Treasury market, against which every other dollar asset is priced, had stopped working. The central bank stood in for the dealers. That is my reading of the order of events. The balance sheet shows how much was bought and when, and it can't show what yields would have done without it.

## Then and Now: A Different Kind of Sell-Off in April 2025

Five years later yields rose again while shares fell. On 2 April 2025 the American government announced tariffs on imports from nearly every country, and within a week the S&P 500 had lost about an eighth of its value. The 10-year yield first fell and then rose by almost half a percentage point in a week. The 10-year yield after its low in both years, and the dollar against the euro over the same days:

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

**This time the dollar fell together with Treasuries, and the shortest bills did not move.**

At first sight it looked like March 2020. The measures from the earlier sections tell a different story. Investors were not paying extra to hold cash, and almost all of the rise in the yield was in the real yield. In 2020 investors sold Treasuries to hold dollars. In 2025 they sold dollar assets and did not keep the dollars.

The Federal Reserve bought nothing in those weeks, and its balance sheet stayed flat. On 9 April the government suspended most of the new tariffs, and by the end of the month the 10-year yield had come down most of the way again.

I take from the two episodes that a rising Treasury yield in a sell-off needs a second look before it gets a name. I would put three series next to it: the yield on the shortest bill, the dollar against other large currencies and the real yield. When bill yields go to zero and the dollar rises, investors are short of cash, and a central bank can end it by buying, as it did in 2020. When bill yields stay put and the dollar falls, investors want less of the country's debt, and buying bonds doesn't solve that. A note of caution is due here: in 2025 the yield started from about 4%, and in 2020 from about half a percent, so the two markets did not start from the same place.

[^fsb]: [Financial Stability Board, Holistic Review of the March Market Turmoil, 17 November 2020](https://www.fsb.org/2020/11/holistic-review-of-the-march-market-turmoil/){:target="_blank"}
[^fed15]: [Federal Reserve, statement of 15 March 2020](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200315a.htm){:target="_blank"}
[^logan]: [Lorie Logan, Federal Reserve Bank of New York, speech of 23 October 2020](https://www.newyorkfed.org/newsevents/speeches/2020/log201023){:target="_blank"}
[^bis]: [Andreas Schrimpf, Hyun Song Shin and Vladyslav Sushko, BIS Bulletin 2, 2 April 2020](https://www.bis.org/publ/bisbull02.htm){:target="_blank"}
[^fed23]: [Federal Reserve, statement of 23 March 2020](https://www.federalreserve.gov/newsevents/pressreleases/monetary20200323a.htm){:target="_blank"}

### Data and method

**Source:** the daily par yield curve rates of the U.S. Department of the Treasury, 1990 to June 2025 and, for the 10-year yield in the third tab of the first chart, up to 31 December 2025, and its daily par real yield curve rates of Treasury Inflation-Protected Securities, 2003 to 2025; the daily closes of the S&P 500 and the closing prices of eight exchange-traded funds via FinancialModelingPrep; the Federal Reserve's weekly H.4.1 release, December 2002 to June 2025; and the daily bilateral exchange rates and central bank policy rates of the Bank for International Settlements.

**How the series is built:** the Treasury derives a par yield for each maturity from the closing prices of its most recently auctioned securities. The real yield is the same kind of par yield for inflation-protected Treasuries. Total assets are those of all Federal Reserve Banks on Wednesday of each week. The exchange rates are one reference rate per day in national currency per US dollar, and the policy rate is the midpoint of the target range for the federal funds rate.

**What I did to it:** I took 9 March 2020 as the start because it is the day of the low of 0.54%, and counted seven trading days to the high of 18 March. I calculated changes in yields in percentage points and subtracted the real from the nominal yield. For every trading day since 1990 I took the change of the S&P 500 and of the 10-year yield over seven trading days and kept the days with a fall in shares of 10% or more. Fund prices are closing prices without interest or dividends. I inverted the exchange rates to the value of each currency in dollars, filled days without a quote with the last rate and left out currencies that did not move against the dollar. Total assets are converted from millions of dollars to dollars.

**Limits:** daily closing values hide the moves within a day, and in March 2020 those were large. The 50 days with a fall in shares of 10% or more overlap, so they stand for about a dozen sell-offs and not for 50 separate ones. Bond funds closed below the value of their holdings in those days, which makes their falls larger than those of the bonds. The nominal minus the real yield mixes expected inflation with the lower liquidity of inflation-protected Treasuries. The prices and yields show what was sold and when, and the names of the sellers come from the sources I quote.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Fixed income docs](/projects/financetoolkit/docs/fixedincome), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Financial Stability Board, "[Holistic Review of the March Market Turmoil](https://www.fsb.org/2020/11/holistic-review-of-the-march-market-turmoil/){:target="_blank"}" (17 November 2020), which describes the phases of the episode across markets and countries. Darrell Duffie, "[Still the World's Safe Haven? Redesigning the U.S. Treasury Market After the COVID-19 Crisis](https://www.brookings.edu/articles/still-the-worlds-safe-haven/){:target="_blank"}" (Hutchins Center Working Paper 62, Brookings, June 2020), on why dealers could not absorb the selling and what central clearing would change. Andreas Schrimpf, Hyun Song Shin and Vladyslav Sushko, "[Leverage and margin spirals in fixed income markets during the Covid-19 crisis](https://www.bis.org/publ/bisbull02.htm){:target="_blank"}" (BIS Bulletin 2, 2 April 2020), on the leveraged positions in Treasuries that were unwound.

{% include ft-charts-script.html %}
