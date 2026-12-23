---
title: "Taper Tantrum 2013: 10-Year Yield Up 1.32 Points"
seo_title: "Taper Tantrum 2013 Explained: Yields, Term Premium, Currencies"
date: 2031-07-29 15:00:00 +0200
last_modified_at: 2029-10-09
permalink: /articles/taper-tantrum-2013
excerpt: "In 2013 the Federal Reserve only said that it might buy fewer bonds one day, and bond yields and currencies around the world moved as if it already had."
description: "The taper tantrum of 2013 explained: the 10-year Treasury yield rose 1.32 points in 87 trading days, the term premium 1.30 points and the rupee lost 19.7%."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "Five years after the financial crisis, the chairman of the Federal Reserve began to talk about when its bond buying might stop. Markets from New York to Mumbai did not wait to find out."
cover:
  image: /assets/images/articles/taper-tantrum-2013/cover.jpg
  alt: "Ben Bernanke in a dark suit sits behind a wooden desk with two microphones and gestures with both hands while he speaks, with an American flag and a dark blue curtain behind him."
  credit: "Chairman Ben Bernanke at the press conference after the Federal Open Market Committee meeting of 19 June 2013, photo by the Federal Reserve, public domain (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Bernanke_Briefing_2013_(9088486134).jpg"
  position: "50% 60%"
  creator: "Federal Reserve"
  license: "https://creativecommons.org/publicdomain/mark/1.0/"
---

In the spring of 2013 the American economy was still climbing out of the financial crisis of 2008. The Federal Reserve had kept its policy rate close to zero for more than four years, and since the turn of the year it had been buying $85 billion of Treasury bonds and mortgage bonds every month, with no end date. The purchases were meant to keep long-term interest rates low, so that companies would invest and families could afford a mortgage.

That spring its chairman, Ben Bernanke, started to talk about when the buying might slow down. He did not stop it, and he did not touch the policy rate. What followed became known as the taper tantrum, after the word for winding the purchases down step by step. How can a central bank move the bond market without doing anything at all? I follow it with daily data from the U.S. Department of the Treasury, the Federal Reserve Bank of New York and the Bank for International Settlements, and compare it with 2021, when the Fed slowed its bond buying again.

## A Few Words From Washington Moved the Bond Market

The first signals were mixed. In May Bernanke told Congress that "a premature tightening of monetary policy could lead interest rates to rise temporarily but would also carry a substantial risk of slowing or ending the economic recovery".[^testimony] The minutes of the Fed's spring meeting came out the same afternoon and pointed the other way, because "a number of participants expressed willingness to adjust the flow of purchases downward as early as the June meeting".[^minutes] Investors now had to guess which of the two to believe.

In June Bernanke gave a clearer signal. At his press conference he said the committee expected to slow the purchases later in 2013 and to end them around the middle of 2014, once unemployment had come down to about 7%. Before that press conference the purchases had no end date, and now the market had a rough timetable. A bond's yield is the return it gives someone who buys it today, and it rises when the price of the bond falls. Yields had already started to climb in May, and over the summer they kept going:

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

**By early September the 10-year yield had risen from about 1.7% to almost 3%, higher than at any time in the two years before.**

Short-term yields moved far less, since Bernanke had said the policy rate would stay where it was. Most of the move was in the longer bonds, the kind the Fed was buying, and households felt it within weeks because American mortgage rates are priced off them. A central bank that was buying mortgage bonds to make home loans cheaper saw the rate on a 30-year mortgage rise by more than a point in a single summer.

## Investors Wanted More for Holding a Long Bond

Why would a long bond fall in price when the central bank still bought as many as before? A 10-year yield is made of two parts. One is the average short-term rate that investors expect over the ten years. The other is the term premium, the extra return they ask for tying up their money in a long bond instead of rolling over short ones. Neither can be observed, but the New York Fed estimates the split every day:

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

**Almost the whole rise came from the term premium, while the expected path of short-term rates hardly changed.**

Two of its economists, Tobias Adrian and Michael Fleming, wrote in August that "nearly all of the recent increase in yields can be explained by a rising term premium".[^lse] Inflation-protected Treasuries point the same way. Their yield rose even more than that of ordinary bonds, which means the return investors asked for after inflation went up, while the inflation they expected came down a little.

A jump like this was what the Fed had tried to prevent. Bernanke had said that slowing the purchases would be "akin to letting up a bit on the gas pedal as the car picks up speed, not to beginning to apply the brakes".[^presser] My reading is that the premium rose because the purchases had pushed it down in the first place, to below zero in 2012, and once the largest buyer had named a date for leaving, investors wanted to be paid again for the risk. The model shows where the rise sits and can't prove why it happened.

## The Jobs Report Became the Day to Watch

Most of the rise came on a handful of days, when the yield moved several times as much as on an ordinary day of the year before:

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

**The biggest day of the summer came in early July, on a Friday when the Fed said nothing and the monthly jobs report came out.**

Some of the other large days were ones on which Bernanke spoke. Because he had tied the end of the purchases to the labour market, every strong jobs report brought that end closer, and the bond market traded on that.

Rises of this size over four months are rare. Since 1990 only three were larger, in 1994, 1996 and 2022. In 1994, when a [surprise rate rise set off a bond market crash](/articles/bond-market-crash-1994), and again in 2022, the Fed was raising its policy rate quickly.

## Money Left the Emerging Markets

In the years of near-zero rates, investors had moved money into emerging markets, where interest rates were higher. A Treasury yield that rises by more than a point makes that trade far less attractive, and money that leaves a country has to be exchanged into dollars on its way out. Over the summer the currencies of countries that relied on foreign money fell hard:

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

**The Indian rupee lost about a fifth of its value against the dollar in three months, and the Brazilian real and the Indonesian rupiah were not far behind.**

Brazil, Indonesia and India raised their interest rates to keep money in the country, even though growth was already slowing. It is the pattern [Mexico went through in 1994](/articles/tequila-crisis-1994), when higher rates in the United States met a country that needed foreign money, though this time no currency peg broke.

Why these countries and not others is still disputed. Barry Eichengreen and Poonam Gupta found that the hardest hit were those that had let their currency rise and their current account deficit (roughly, the shortfall they had to finance from abroad) widen during the years of purchases, and those with large and liquid financial markets, where investors could sell most easily. In their data lower debt or higher reserves "did not provide insulation".[^eg] An IMF staff note of 2014 concluded that the pressure was "more subdued in countries with stronger fundamentals, deeper financial markets, and better growth prospects".[^imf] The exchange rates show who fell and when, but can't settle which of the two views is right.

## When the Cuts Came, Nobody Panicked

By September the market expected the first cut in the purchases, and it did not come. The committee decided "to await more evidence that progress will be sustained before adjusting the pace of its purchases", and named the tightening of financial conditions of recent months as a risk to the economy.[^sept] The Fed was worried about the very rise in yields that its own words had caused, and the yield fell sharply that day. The first cut was announced in December, a small one of $10 billion a month, and more cuts followed at the meetings of 2014 until the purchases ended in October of that year:

{% capture code_taper %}
```python
# pip install financetoolkit
from financetoolkit import Economics, FixedIncome

fixedincome = FixedIncome(start_date="2013-01-02", end_date="2025-12-31")

ten_year = fixedincome.get_treasury_rates()["10 Year"].dropna()
ten_year.index = ten_year.index.astype(str)

# the first tab: 2013 and 2014, and the change over 2014 in points
two_years = ten_year.loc["2013-01-02":"2014-12-31"]
change_2014 = ten_year.loc["2014-12-31"] - ten_year.loc["2013-12-31"]

# the third tab: the same yield up to the end of 2025
end_2025 = ten_year.loc["2025-12-31"]

economics = Economics(start_date="2013-01-01", end_date="2014-12-31")

# total assets of the Federal Reserve each Wednesday, in millions of dollars
assets = economics.get_central_bank_balance_sheet(countries="United States", period="weekly")["United States"]
assets = assets * 1_000_000
```
{% endcapture %}
{% include ft-chart.html id="tt-taper" src="/assets/data/article-charts.json" label="The 10-year US Treasury yield in 2013 and 2014, the total assets of the Federal Reserve, and the 10-year yield from 2013 to 2025" code=code_taper mcp="What was the 10-year US Treasury par yield on each day from 2 January 2013 to 31 December 2025, how much did it change between 31 December 2013 and 31 December 2014, what was it on 31 December 2025, and what were the weekly total assets of the Federal Reserve in 2013 and 2014?" %}

**In the year the purchases were cut to zero, the 10-year yield fell by almost a point.**

That makes sense if bond prices move when investors change their view of future purchases. By January 2014 the whole plan had been in the price for half a year, so a cut that came as announced told the market nothing new. Other things pulled yields down in 2014 too, such as lower inflation and falling yields in Europe, and the data can't separate them from the purchases.

Low yields lasted long after the purchases ended. In the summer of 2020, when the pandemic closed much of the economy and the Fed bought bonds again, the 10-year yield fell to about half a percent. It climbed to almost 5% in the autumn of 2023, after the Fed had raised its rate quickly to fight the highest inflation in forty years. At the end of December 2025 it was 4.18%, well above anything the tantrum had reached.

## Then and Now: In 2021 the Fed Gave Fair Warning

The Fed had to do the same thing again eight years later, and this time it prepared the ground. It had been buying $120 billion of bonds a month since the pandemic. In August 2021 its chairman Jerome Powell said at the central bankers' meeting at Jackson Hole that it "could be appropriate to start reducing the pace of asset purchases" before the end of the year.[^powell] The cuts in the purchases started in November and were doubled in December:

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

**After the warning of 2021 the 10-year yield rose less than half as much as it had over the same span in 2013.**

The rise also came from a different place. In 2021 the 2-year yield rose and the term premium fell. With prices rising fast, investors expected rate rises to come sooner, and they did not demand a higher return for holding a long bond.

I take from the two episodes that a bond market can absorb the end of a purchase programme that is announced well ahead, and that it reacts sharply when it has to guess about that end. To tell the two apart while it happens, I would watch the term premium next to the 2-year yield, since a jump in the premium while the 2-year yield moves much less is the pattern of 2013. The comparison has a limit, because in 2021 the Fed ended its purchases to fight inflation, while in 2013 the reason was the recovery. The two tapers did not meet the same market.

[^testimony]: [Ben Bernanke, testimony to Congress, 22 May 2013](https://www.federalreserve.gov/newsevents/testimony/bernanke20130522a.htm){:target="_blank"}
[^minutes]: [Federal Reserve, minutes of the meeting of 30 April and 1 May 2013](https://www.federalreserve.gov/monetarypolicy/fomcminutes20130501.htm){:target="_blank"}
[^presser]: [Federal Reserve, transcript of the press conference of 19 June 2013](https://www.federalreserve.gov/mediacenter/files/FOMCpresconf20130619.pdf){:target="_blank"}
[^lse]: [Tobias Adrian and Michael Fleming, Liberty Street Economics, August 2013](https://libertystreeteconomics.newyorkfed.org/2013/08/the-recent-bond-market-selloff-in-historical-perspective/){:target="_blank"}
[^eg]: [Barry Eichengreen and Poonam Gupta, World Bank Policy Research Working Paper 6754](https://ideas.repec.org/p/wbk/wbrwps/6754.html){:target="_blank"}
[^imf]: [IMF Staff Discussion Note 14/09, September 2014](https://www.imf.org/external/pubs/ft/sdn/2014/sdn1409.pdf){:target="_blank"}
[^sept]: [Federal Reserve, statement of 18 September 2013](https://www.federalreserve.gov/newsevents/pressreleases/monetary20130918a.htm){:target="_blank"}
[^powell]: [Jerome Powell, speech at Jackson Hole, 27 August 2021](https://www.federalreserve.gov/newsevents/speech/powell20210827a.htm){:target="_blank"}

### Data and method

**Source:** the daily par yield curve rates of the U.S. Department of the Treasury, 1990 to 2022, and to 31 December 2025 for the last tab of the fifth chart; the Treasury's daily par real yield curve rates of Treasury Inflation-Protected Securities, 2013; the daily term premium estimates of the Federal Reserve Bank of New York after Adrian, Crump and Moench, 2012 to 2021; Freddie Mac's weekly Primary Mortgage Market Survey, 2013; the Federal Reserve's weekly H.4.1 release, 2013 and 2014; and the daily bilateral exchange rates and central bank policy rates of the Bank for International Settlements, 2013.

**How the series is built:** the Treasury derives a par yield for each maturity from the closing prices of its most recently auctioned securities. The real yield is the same kind of par yield for inflation-protected Treasuries, which pay consumer price inflation on top of their yield. The term premium comes from a model that splits a fitted zero-coupon yield into the expected average short rate and a premium. The exchange rates are one reference rate per day in national currency per US dollar.

**What I did to it:** I took 2 May 2013 as the start because it is the last day of the year's low of 1.66%, and counted 87 trading days to the high of 5 September. I calculated changes in percentage points, subtracted the real from the nominal yield, divided each daily change by the standard deviation of the 252 changes before it, and took the difference of the yield over 87 trading days for every day since 1990. I inverted the exchange rates to the value of each currency in dollars, filled days without a quote with the last rate, rebased to 21 May 2013 and took each currency's lowest value up to 5 September. Total assets are converted from millions of dollars to dollars.

**Limits:** a term premium can't be observed, and other models put its level elsewhere. The fitted 10-year yield of the model was 3.14% on 5 September 2013 against a par yield of 2.98%, so its two parts explain a rise of 1.48 points where the par yield rose 1.32. Daily closing values hide the moves within a day. A move in units of volatility compares days and is not a probability. The exchange rates say nothing about the capital flows behind them, and I name the causes of single days from the calendar of the Federal Reserve and the jobs report, which the yields themselves can't confirm.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Fixed income docs](/projects/financetoolkit/docs/fixedincome), [Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Tobias Adrian and Michael Fleming, "[The Recent Bond Market Selloff in Historical Perspective](https://libertystreeteconomics.newyorkfed.org/2013/08/the-recent-bond-market-selloff-in-historical-perspective/){:target="_blank"}" (Liberty Street Economics, 5 August 2013), which sets the rise against earlier ones and attributes it to the term premium. Barry Eichengreen and Poonam Gupta, "[Tapering Talk: The Impact of Expectations of Reduced Federal Reserve Security Purchases on Emerging Markets](https://ideas.repec.org/p/wbk/wbrwps/6754.html){:target="_blank"}" (World Bank Policy Research Working Paper 6754, 2014), on which countries were hit and why. Ratna Sahay, Vivek Arora, Thanos Arvanitis, Hamid Faruqee, Papa N'Diaye, Tommaso Mancini-Griffoli and an IMF team, "[Emerging Market Volatility: Lessons from the Taper Tantrum](https://www.imf.org/external/pubs/ft/sdn/2014/sdn1409.pdf){:target="_blank"}" (IMF Staff Discussion Note 14/09, September 2014), on the policy responses and what worked.

{% include ft-charts-script.html %}
