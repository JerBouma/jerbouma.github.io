---
title: "Taper Tantrum 2013: 10-Year Yield Up 1.32 Points"
seo_title: "Taper Tantrum 2013 Explained: Yields, Term Premium, Currencies"
date: 2028-05-16 15:00:00 +0200
last_modified_at: 2028-05-16
permalink: /articles/taper-tantrum-2013
excerpt: "Between 2 May and 5 September 2013 the 10-year US Treasury yield rose 1.32 percentage points, to 2.98% from 1.66%, while the Federal Reserve kept buying $85 billion of bonds a month. It had only said that it might buy less."
description: "The taper tantrum of 2013 explained: the 10-year Treasury yield rose 1.32 points in 87 trading days, the term premium 1.30 points and the rupee lost 19.7%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In the summer of 2013 the Federal Reserve kept buying bonds and left its policy rate alone. Saying that it might slow down later was enough to move bond yields and currencies around the world."
key_points:
  - "The 10-year Treasury yield rose 1.32 percentage points in the 87 trading days to 5 September 2013, to 2.98% from 1.66%, its largest rise over that span since June 1996."
  - "The estimated term premium rose 1.30 points and the expected short rate 0.18 points, and the Indian rupee lost 19.7% against the dollar between 21 May and 28 August 2013."
  - "Purchases were first cut in January 2014 and ended in October 2014. Over 2014 the yield fell 0.87 points, to 2.17% from 3.04%."
cover:
  image: /assets/images/articles/taper-tantrum-2013/cover.jpg
  alt: "Ben Bernanke in a dark suit sits behind a wooden desk with two microphones and gestures with both hands while he speaks, with an American flag and a dark blue curtain behind him."
  credit: "Chairman Ben Bernanke at the press conference after the Federal Open Market Committee meeting of 19 June 2013, photo by the Federal Reserve, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Bernanke_Briefing_2013_(9088486134).jpg"
  position: "50% 60%"
  creator: "Federal Reserve"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

On Thursday 5 September 2013 the yield on 10-year US Treasury bonds closed at 2.98%. On 2 May, 87 trading days earlier, it had been 1.66%, the lowest level of the year.

What had the Federal Reserve done in those four months to raise the yield by 1.32 percentage points? Its policy rate stayed in the range of 0% to 0.25%, and it bought $85 billion of bonds every month, as it had since January. What changed is that its chairman, Ben Bernanke, said the purchases might slow later in the year, and the market did not wait for that. The episode became known as the taper tantrum, and it shows that the price of a long bond depends on what its largest buyer is expected to do, more than on what that buyer does on the day. I follow it with the daily yields of the U.S. Department of the Treasury from 1990 to 2022, the Treasury's real yields, the term premium estimates of the Federal Reserve Bank of New York and the exchange rates and policy rates of the Bank for International Settlements, and compare it with the taper that was announced in November 2021.

## The 10-Year Yield Rose 1.32 Points in 87 Trading Days

Since [December 2012](https://www.federalreserve.gov/newsevents/pressreleases/monetary20121212a.htm){:target="_blank"} the Federal Reserve had been buying $45 billion of longer-term Treasury securities and $40 billion of mortgage-backed securities a month, without an end date. Its [statement of 1 May 2013](https://www.federalreserve.gov/newsevents/pressreleases/monetary20130501a.htm){:target="_blank"} said that it was "prepared to increase or reduce the pace of its purchases". On 22 May Bernanke [told Congress](https://www.federalreserve.gov/newsevents/testimony/bernanke20130522a.htm){:target="_blank"} that "a premature tightening of monetary policy could lead interest rates to rise temporarily but would also carry a substantial risk of slowing or ending the economic recovery". The [minutes](https://www.federalreserve.gov/monetarypolicy/fomcminutes20130501.htm){:target="_blank"} that came out the same afternoon pointed the other way, because "a number of participants expressed willingness to adjust the flow of purchases downward as early as the June meeting".

The clearest signal came four weeks later. At his [press conference of 19 June](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20130619.pdf){:target="_blank"} Bernanke said the committee expected to slow the purchases later in 2013 and to end them "around midyear" in 2014, when the unemployment rate "would likely be in the vicinity of 7 percent". Treasury yields at three maturities through 2013, and the mortgage rate in the second tab:

{% capture code_yields %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="2013-01-02", end_date="2013-12-31")

# the par yields the Treasury publishes each day
treasury = fixedincome.get_treasury_rates()
treasury.index = treasury.index.astype(str)
yields = treasury[["10 Year", "5 Year", "2 Year"]]

# the rise between the low of 2 May and the high of 5 September 2013, in points
rise = treasury.loc["2013-09-05"] - treasury.loc["2013-05-02"]

economics = Economics(start_date="2013-01-01", end_date="2013-12-31")

# the weekly average rate on a 30-year fixed mortgage
mortgage = economics.get_mortgage_rate_30_year()["United States"]
```
{% endcapture %}
{% include ft-chart.html id="tt-yields" src="/assets/data/article-charts.json" label="10-year, 5-year and 2-year US Treasury yields in 2013, and the 30-year fixed mortgage rate" code=code_yields mcp="What were the 2-year, 5-year and 10-year US Treasury par yields on each day from 2 January 2013 to 31 December 2013, how much did each of them rise between 2 May 2013 and 5 September 2013, and what was the weekly 30-year fixed mortgage rate in the United States over the same year?" %}

**The 10-year yield went from 1.66% on 2 May to 2.98% on 5 September 2013, a rise of 1.32 percentage points in 87 trading days.** It had last been that high on 28 July 2011. On 21 May, the day before Bernanke spoke to Congress, the yield was already at 1.94%, so 0.28 points of the rise came before the testimony.

The rise was not the same along the curve. The 2-year yield rose 0.32 points over those four months, the 5-year yield 1.20 points and the 30-year yield 1.06 points. A 2-year yield follows the policy rate expected over the next two years, and that expectation hardly moved. The move sat in the maturities the Federal Reserve was buying.

Households noticed it within weeks. The average rate on a 30-year fixed mortgage went from 3.35% in the week of 2 May to 4.58% in the week of 22 August, 1.23 points more and the highest since July 2011. A central bank that was buying mortgage bonds to lower mortgage rates saw them rise by more than a third.

## The Term Premium Rose 1.30 Points and Rate Expectations 0.18

A 10-year yield can be split in two ways, and both say the same about 2013. The first split is between the real yield, which is what inflation-protected Treasuries pay on top of inflation, and the inflation that makes both bonds pay the same. The second is between the average short rate that investors expect over the 10 years and the term premium, the extra return they ask for holding a long bond instead of rolling over short ones. Both splits of the 10-year yield through 2013:

{% capture code_split %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="2013-01-02", end_date="2013-12-31")

nominal = fixedincome.get_treasury_rates()["10 Year"]
nominal.index = nominal.index.astype(str)

economics = Economics(start_date="2013-01-02", end_date="2013-12-31")

# the 10-year yield of inflation-protected Treasuries
real = economics.get_real_yield_curve(countries="United States")["United States"]["10Y"]
real.index = real.index.astype(str)

split = pd.DataFrame({"Nominal": nominal, "Real": real}).dropna()
split["Nominal minus real"] = split["Nominal"] - split["Real"]

# the term premium and the expected short rate of Adrian, Crump and Moench
premium = fixedincome.get_term_premium()
premium.index = premium.index.astype(str)
model = pd.DataFrame({"Term premium": premium["Term Premium"]["10Y"], "Expected short rate": premium["Expected Short Rate"]["10Y"]})

# the change of each part between 2 May and 5 September 2013, in points
change_split = split.loc["2013-09-05"] - split.loc["2013-05-02"]
change_model = model.loc["2013-09-05"] - model.loc["2013-05-02"]
```
{% endcapture %}
{% include ft-chart.html id="tt-split" src="/assets/data/article-charts.json" label="The 10-year real yield and the inflation priced into Treasuries in 2013, and the 10-year term premium and expected short rate" code=code_split mcp="What were the 10-year real yield of US Treasury Inflation-Protected Securities and the 10-year US Treasury par yield on each day from 2 January 2013 to 31 December 2013, and how much did the 10-year term premium and the expected short rate of the Adrian, Crump and Moench model change between 2 May 2013 and 5 September 2013?" %}

The real yield went from -0.62% on 2 May to 0.92% on 5 September, a rise of 1.54 points, which is more than the nominal yield rose. The inflation priced into the two bonds therefore fell, by 0.22 points to 2.06%. On 7 June the real yield was positive for the first time since January 2012. Expected inflation therefore doesn't explain the sell-off, and what investors asked for was a higher return after inflation.

**In the model of Adrian, Crump and Moench the term premium rose from 0.27% to 1.57%, or 1.30 points, and the expected short rate over 10 years from 1.39% to 1.57%, or 0.18 points.** Two economists of the New York Fed, Tobias Adrian and Michael Fleming, [reached the same conclusion](https://libertystreeteconomics.newyorkfed.org/2013/08/the-recent-bond-market-selloff-in-historical-perspective/){:target="_blank"} while it was happening. Their estimates of August 2013 "suggest that nearly all of the recent increase in yields can be explained by a rising term premium".

That is what the Federal Reserve had tried to prevent. Bernanke said at the press conference that slowing the purchases would be "akin to letting up a bit on the gas pedal as the car picks up speed, not to beginning to apply the brakes", and that the policy rate would stay where it was long after the purchases ended. The market believed the part about the policy rate, as the 2-year yield shows. My reading is that the premium rose because the purchases had pushed it down in the first place, to -0.14% in June 2012, and the price of a long bond then depended on a buyer who had named a date for leaving. The model shows where the rise sits and can't prove why it happened.

## Ten Days at Twice the Usual Move Add Up to 1.22 Points

Most of the rise came on a handful of days. A change in a yield says little without knowing what is normal for that market, so I divide each daily change by the standard deviation of the 252 daily changes before it. That gives the move in units of an ordinary day of the year before, which in the summer of 2013 was about 0.04 points. Each day's change of the 10-year yield from May to September 2013 in those units, and the change over 87 trading days since 1990 in the second tab:

{% capture code_moves %}
```python
# pip install financetoolkit
from financetoolkit import Econometrics, FixedIncome

fixedincome = FixedIncome(start_date="1990-01-01", end_date="2022-12-30")

ten_year = fixedincome.get_treasury_rates()["10 Year"].dropna()
ten_year.index = ten_year.index.astype(str)

# each daily change against the volatility of the 252 changes before it
econometrics = Econometrics(data=ten_year.loc["2012-01-03":"2013-12-31"].to_frame("10-year Treasury yield"), changes="difference")

moves = econometrics.get_move_significance()
moves.index = moves.index.astype(str)
in_volatility = moves["Volatility Multiple"]["10-year Treasury yield"].loc["2013-05-01":"2013-09-30"]

# the days of the rise at two or more units, and what they add up to in points
during_rise = in_volatility.loc["2013-05-03":"2013-09-05"]
large_days = during_rise[during_rise >= 1.95].index
added = ten_year.diff()[large_days].sum()

# the change of the yield over 87 trading days, the distance between 2 May and 5 September 2013
over_87_days = ten_year.diff(87).dropna()
```
{% endcapture %}
{% include ft-chart.html id="tt-moves" src="/assets/data/article-charts.json" label="Daily changes of the 10-year US Treasury yield in units of volatility from May to September 2013, and the change of the yield over 87 trading days from 1990 to 2022" code=code_moves mcp="How significant was each daily move of the 10-year US Treasury par yield between 1 May 2013 and 30 September 2013, measured as the change in units of its trailing 252-day volatility, and what were the largest rises of that yield over 87 trading days between 1990 and 2022?" %}

**On 10 of the 87 trading days the yield rose by two or more times its usual daily move, and those 10 days add up to 1.22 points, against 1.32 points for the whole rise.** On the other 77 days together the yield rose 0.10 points.

Most of those days can be tied to an event. The day of Bernanke's testimony, 22 May, came to 2.2 units and the day of the press conference, 19 June, to 3.2. The largest was Friday 5 July, with 0.21 points and 4.9 units, the highest multiple for a rise since March 1996. The Federal Reserve said nothing that day. The monthly jobs report came out, as it did on 3 May and 7 June, two of the other nine. Because the purchases had been tied to the labour market, every strong jobs figure brought the end of the purchases closer, and the bond market traded it that way.

Over 87 trading days the rise of 1.32 points was the largest since June 1996, and no later rise matched it until April 2022. The second tab shows three periods with larger rises between 1990 and 2022, of 1.66 points to May 1994, 1.37 points to June 1996 and 1.60 points to May 2022. In 1994 and in 2022 the Federal Reserve was raising its policy rate. In 2013 the policy rate stayed where it was.

## The Rupee Lost 19.7% Against the Dollar

The yield on Treasuries is the rate against which the rest of the world borrows in dollars, so the rise did not stay in the United States. During the years of bond purchases, investors had moved money into emerging markets for the higher interest there. A Treasury yield that rises by more than a point makes that trade less attractive, and money that leaves a country has to be exchanged into dollars first. The currencies of India, Brazil and Indonesia against the dollar in 2013, the largest fall of 16 currencies in the second tab and three policy rates in the third:

{% capture code_currencies %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="2013-01-02", end_date="2013-12-31")

countries = ["India", "Brazil", "Indonesia", "Turkey", "South Africa", "Australia", "Malaysia", "Mexico", "Philippines", "Thailand", "Chile", "Russia", "South Korea", "Poland", "Euro Area", "China"]

# the BIS gives each currency per US dollar, one rate per day
rates = economics.get_exchange_rates(period="daily")[countries]
rates.index = rates.index.astype(str)
rates = rates.ffill()

# the value of each currency in dollars, with 21 May 2013 at 100
in_dollars = rates.loc["2013-05-21"] / rates * 100

# the largest fall of each currency between 21 May and 5 September 2013
largest_fall = (in_dollars.loc["2013-05-21":"2013-09-05"].min() / 100 - 1).sort_values()

# the policy rates that answered
policy = economics.get_central_bank_policy_rate(period="daily")[["Brazil", "Indonesia", "India"]]
```
{% endcapture %}
{% include ft-chart.html id="tt-currencies" src="/assets/data/article-charts.json" label="The Indian rupee, the Brazilian real and the Indonesian rupiah against the US dollar in 2013, the largest fall of 16 currencies between 21 May and 5 September 2013, and the policy rates of Brazil, Indonesia and India" code=code_currencies mcp="According to the BIS daily exchange rates, how much did the Indian rupee, the Brazilian real, the Indonesian rupiah, the Turkish lira and the South African rand lose against the US dollar between 21 May 2013 and their lowest day up to 5 September 2013, and how did the central bank policy rates of Brazil, Indonesia and India change during 2013?" %}

**The Indian rupee went from 55.42 per dollar on 21 May to 68.98 on 28 August 2013, a loss of 19.7% of its value in dollars and its lowest rate up to that day.** The Brazilian real had lost 16.3% by 22 August and the Indonesian rupiah 15.9% by 5 September. Of the 16 currencies in the second tab, 12 fell by 5% or more at some point in those months, while the euro and the Chinese yuan lost less than half a percent.

Three of the central banks raised rates into a slowing economy to keep money in the country. Brazil's policy rate went from 7.5% in May to 10% at the end of November, Indonesia's from 5.75% to 7.5%, and India's from 7.25% to 7.75% after a cut as late as 3 May. It is the pattern [Mexico went through in 1994](/articles/tequila-crisis-1994), when higher rates in the United States met a country that needed foreign money, though no currency peg broke in 2013.

Why these countries and not others is disputed. Barry Eichengreen and Poonam Gupta [found](https://ideas.repec.org/p/wbk/wbrwps/6754.html){:target="_blank"} that the countries hit hardest were those that had let their currency appreciate and their current account deficit widen during the years of purchases, and those with large and liquid financial markets, where investors could sell most easily. In their data lower debt or higher reserves "did not provide insulation". An [IMF staff note](https://www.imf.org/external/pubs/ft/sdn/2014/sdn1409.pdf){:target="_blank"} of 2014 concluded that pressure was "more subdued in countries with stronger fundamentals, deeper financial markets, and better growth prospects". The exchange rates here show who fell and when, and can't settle which of the two is right.

## Yields Fell 0.87 Points While the Purchases Were Cut

The slowdown that markets had priced for September did not come. On 18 September 2013 the committee [decided](https://www.federalreserve.gov/newsevents/pressreleases/monetary20130918a.htm){:target="_blank"} "to await more evidence that progress will be sustained before adjusting the pace of its purchases", and named "the tightening of financial conditions observed in recent months" as a risk to the economy. The 10-year yield fell 0.17 points that day, 3.7 times its usual move. The 10-year yield through 2013 and 2014, and the Federal Reserve's balance sheet in the second tab:

{% capture code_taper %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="2013-01-02", end_date="2014-12-31")

ten_year = fixedincome.get_treasury_rates()["10 Year"].dropna()
ten_year.index = ten_year.index.astype(str)

# the change over 2014, in points
change_2014 = ten_year.loc["2014-12-31"] - ten_year.loc["2013-12-31"]

economics = Economics(start_date="2013-01-01", end_date="2014-12-31")

# total assets of the Federal Reserve each Wednesday, in millions of dollars
assets = economics.get_central_bank_balance_sheet(countries="United States", period="weekly")["United States"]
assets = assets * 1_000_000
```
{% endcapture %}
{% include ft-chart.html id="tt-taper" src="/assets/data/article-charts.json" label="The 10-year US Treasury yield in 2013 and 2014, and the total assets of the Federal Reserve" code=code_taper mcp="What was the 10-year US Treasury par yield on each day from 2 January 2013 to 31 December 2014, how much did it change between 31 December 2013 and 31 December 2014, and what were the weekly total assets of the Federal Reserve over those two years?" %}

The cut came three months later. On 18 December 2013 the committee [announced](https://www.federalreserve.gov/newsevents/pressreleases/monetary20131218a.htm){:target="_blank"} that from January it would buy $40 billion of Treasuries and $35 billion of mortgage-backed securities a month, $10 billion less in total. The yield rose 0.04 points that day, to 2.89%. More cuts followed at the meetings of 2014, and on 29 October 2014 the committee "[decided to conclude its asset purchase program](https://www.federalreserve.gov/newsevents/pressreleases/monetary20141029a.htm){:target="_blank"}".

**The 10-year yield ended 2013 at 3.04%, its high of the year, and ended 2014 at 2.17%, so it fell 0.87 points in the year in which the purchases were cut to zero.** The estimated term premium fell from 1.86% to 0.03% over the same year. Meanwhile the balance sheet kept growing, from $3.32 trillion in the second week of May 2013 to $4.49 trillion at the end of October 2014.

So the yield rose while the Federal Reserve bought at full pace and fell while it bought less every few weeks. That makes sense only if the price of a bond moves when the expected path of purchases changes. By January 2014 the whole path had been in the price for half a year, and each cut that came as announced changed nothing about it. Other things pulled yields down in 2014 too, such as lower inflation and falling yields in Europe, and these charts can't separate them from the purchases.

## Then and Now: In 2021 the Same Signal Moved the Yield 0.29 Points

The Federal Reserve got a second attempt eight years later. It had been buying $120 billion of bonds a month, and on 27 August 2021 its chairman Jerome Powell [said](https://www.federalreserve.gov/newsevents/speech/powell20210827a.htm){:target="_blank"} at Jackson Hole that it "could be appropriate to start reducing the pace of asset purchases" before the end of 2021. On 3 November 2021 the committee [decided](https://www.federalreserve.gov/newsevents/pressreleases/monetary20211103a.htm){:target="_blank"} to cut the purchases by $15 billion a month, and on 15 December it [doubled](https://www.federalreserve.gov/newsevents/pressreleases/monetary20211215a.htm){:target="_blank"} that to $30 billion. The change of the 10-year yield over the 87 trading days after each signal, and the yields of 2021 in the second tab:

{% capture code_then_now %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import FixedIncome

fixedincome = FixedIncome(start_date="2013-01-02", end_date="2022-01-31")

treasury = fixedincome.get_treasury_rates()
treasury.index = treasury.index.astype(str)
ten_year = treasury["10 Year"].dropna()


def since(start: str) -> pd.Series:
    """The change of the 10-year yield over the 87 trading days after start."""
    position = ten_year.index.get_loc(start)
    window = ten_year.iloc[position : position + 88]
    return (window - window.iloc[0]).reset_index(drop=True)


# day 0 is the last trading day before the signal
aligned = pd.DataFrame({"From 21 May 2013": since("2013-05-21"), "From 26 August 2021": since("2021-08-26")})

# the 10-year yield, the 2-year yield and the term premium in the second half of 2021
premium = fixedincome.get_term_premium()["Term Premium"]["10Y"]
premium.index = premium.index.astype(str)
parts = pd.DataFrame({"10-year yield": ten_year, "2-year yield": treasury["2 Year"], "Term premium": premium}).loc["2021-07-01":"2021-12-31"].dropna()
change = parts.loc["2021-12-31"] - parts.loc["2021-08-26"]
```
{% endcapture %}
{% include ft-chart.html id="tt-then-now" src="/assets/data/article-charts.json" label="The change of the 10-year US Treasury yield over the 87 trading days after 21 May 2013 and after 26 August 2021, and the 10-year yield, the 2-year yield and the 10-year term premium in the second half of 2021" code=code_then_now mcp="How much did the 10-year US Treasury par yield change between 21 May 2013 and 24 September 2013 and between 26 August 2021 and 3 January 2022, and how much did the 2-year US Treasury par yield and the 10-year term premium of the Adrian, Crump and Moench model change between 26 August 2021 and 31 December 2021?" %}

**In the 87 trading days after 26 August 2021 the 10-year yield rose 0.29 points, against 0.73 points over the same span after 21 May 2013 and 1.04 points at the highest point of that span.** On the day of the decision itself, 3 November 2021, the yield rose 0.04 points, which is one ordinary day. Between Powell's speech and 3 January 2022 no day came to three times the usual move upwards, where the rise of 2013 had five.

In 2021 the other half of the yield moved. Between 26 August and 31 December 2021 the 2-year yield rose 0.48 points and the estimated term premium fell 0.17 points. Over the 87 trading days after 21 May 2013 it was the reverse, with 0.09 points for the 2-year yield and 0.82 points for the premium. In 2021 investors expected rate rises to come sooner, and they did not ask more for holding the long bond.

In 2021 the signal came more than two months before the decision, in a prepared speech. In 2013 the market had to piece it together within three weeks from a statement, a testimony and a set of minutes that did not say the same thing. I take from the two episodes that a bond market can absorb the end of a purchase programme, and reacts when it has to guess at it. To see which of the two is happening I would watch the term premium next to the 2-year yield, and the daily change of the 10-year yield in units of its own volatility. A week with several days above two units and a 2-year yield that stays put is the pattern of 2013. The comparison has a limit, because in 2021 the purchases were ended to fight inflation and in 2013 the recovery was the reason, so the two tapers did not meet the same market.

### Data and method

**Source:** the daily par yield curve rates of the U.S. Department of the Treasury, 1990 to 2022; the Treasury's daily par real yield curve rates of Treasury Inflation-Protected Securities, 2013; the daily term premium estimates of the Federal Reserve Bank of New York after Adrian, Crump and Moench, 2012 to 2021; Freddie Mac's weekly Primary Mortgage Market Survey, 2013; the Federal Reserve's weekly H.4.1 release, 2013 and 2014; and the daily bilateral exchange rates and central bank policy rates of the Bank for International Settlements, 2013.

**How the series is built:** the Treasury derives a par yield for each maturity from the closing prices of its most recently auctioned securities. The real yield is the same kind of par yield for inflation-protected Treasuries, which pay consumer price inflation on top of their yield. The term premium comes from a model that splits a fitted zero-coupon yield into the expected average short rate and a premium. The exchange rates are one reference rate per day in national currency per US dollar.

**What I did to it:** I took 2 May 2013 as the start because it is the last day of the year's low of 1.66%, and counted 87 trading days to the high of 5 September. I calculated changes in percentage points, subtracted the real from the nominal yield, divided each daily change by the standard deviation of the 252 changes before it, and took the difference of the yield over 87 trading days for every day since 1990. I inverted the exchange rates to the value of each currency in dollars, filled days without a quote with the last rate, rebased to 21 May 2013 and took each currency's lowest value up to 5 September. Total assets are converted from millions of dollars to dollars.

**Limits:** a term premium can't be observed, and other models put its level elsewhere. The fitted 10-year yield of the model was 3.14% on 5 September 2013 against a par yield of 2.98%, so its two parts explain a rise of 1.48 points where the par yield rose 1.32. Daily closing values hide the moves within a day. A move in units of volatility compares days and is not a probability. The exchange rates say nothing about the capital flows behind them, and I name the causes of single days from the calendar of the Federal Reserve and the jobs report, which the yields themselves can't confirm.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Fixed income docs](/projects/financetoolkit/docs/fixedincome), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Tobias Adrian and Michael Fleming, "[The Recent Bond Market Selloff in Historical Perspective](https://libertystreeteconomics.newyorkfed.org/2013/08/the-recent-bond-market-selloff-in-historical-perspective/){:target="_blank"}" (Liberty Street Economics, 5 August 2013), which sets the rise against earlier ones and attributes it to the term premium. Barry Eichengreen and Poonam Gupta, "[Tapering Talk: The Impact of Expectations of Reduced Federal Reserve Security Purchases on Emerging Markets](https://ideas.repec.org/p/wbk/wbrwps/6754.html){:target="_blank"}" (World Bank Policy Research Working Paper 6754, 2014), on which countries were hit and why. Ratna Sahay, Vivek Arora, Thanos Arvanitis, Hamid Faruqee, Papa N'Diaye, Tommaso Mancini-Griffoli and an IMF team, "[Emerging Market Volatility: Lessons from the Taper Tantrum](https://www.imf.org/external/pubs/ft/sdn/2014/sdn1409.pdf){:target="_blank"}" (IMF Staff Discussion Note 14/09, September 2014), on the policy responses and what worked.

{% include ft-charts-script.html %}
