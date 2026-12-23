---
title: "Black Wednesday 1992: Why the Pound Left the ERM"
seo_title: "Black Wednesday 1992 Explained: The Pound Leaves the ERM"
date: 2032-07-20 15:00:00 +0200
last_modified_at: 2030-06-04
permalink: /articles/black-wednesday-1992
excerpt: "On a Wednesday in September 1992 Britain spent a whole day defending the pound and gave up that evening. The years after it went better than many people expected."
description: "Black Wednesday 1992 explained with data: two rate rises in one day, a pound that fell 16.0% against the D-mark after leaving the ERM, and why the peg could not hold."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "In 1990 Britain tied the pound to the German D-mark to bring its inflation down. Two years later the economy had still not recovered from a recession, and the market stopped believing in the promise."
cover:
  image: /assets/images/articles/black-wednesday-1992/cover.jpg
  alt: "Colour photograph of Threadneedle Street in the City of London in July 1993, with the Bank of England on the left, the portico of the Royal Exchange on the right, a double-decker bus and office towers behind."
  credit: "Threadneedle Street outside the Royal Exchange and the Bank of England, London, 17 July 1993, photo by Martin Wheatley, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Threadneedle_Street,_London_outside_Royal_Exchange_looking_towards_Tower_42,_July_1993.jpg"
  position: "50% 55%"
  creator: "Martin Wheatley"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

On the morning of Wednesday 16 September 1992 the Bank of England raised its lending rate from 10% to 12%. Traders kept selling pounds all the same, and later that day the Bank announced a second rise, to 15%, which made no difference either. Just after half past seven that evening the Chancellor of the Exchequer, Norman Lamont, announced that the pound was leaving the Exchange Rate Mechanism, the European system that had tied it to the German D-mark for almost two years. The second rise was withdrawn before it ever took effect.

The day became known as Black Wednesday. It was a hard defeat for the government of John Major, who as Chancellor had taken Britain into the mechanism in the first place. Why could a country that had staked its name on a fixed exchange rate not keep it, and what happened to the pound and to the British economy once it was free again?

## Britain Borrowed Germany's Reputation

At the end of the 1980s prices in Britain were rising fast, and the government wanted an anchor to bring them under control. The obvious one was Germany, whose central bank, the Bundesbank, had the best record on inflation in Europe. In October 1990 the pound joined the mechanism at a central rate of 2.95 D-marks, with a band around it in which the pound could move. If the pound sank to the bottom of that band, the Bank of England had to buy every pound that was offered.

A fixed exchange rate also ties two interest rates together. If the pound can't fall against the D-mark, nobody has a reason to keep money in pounds at a lower rate than in D-marks, so British rates could not stay below German ones for long. The rates of the two central banks moved towards each other:

{% capture code_rates %}
```python
# pip install financetoolkit
from financetoolkit import Economics

economics = Economics(start_date="1989-01-01", end_date="1993-12-31")

policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
policy_rates = policy_rates[["United Kingdom", "Germany"]].ffill().loc["1989-01-02":"1993-12-31"]

# the British rate minus the German rate, in percentage points
gap = (policy_rates["United Kingdom"] - policy_rates["Germany"]) * 100
gap_before_entry = gap.loc["1990-10-05"]
smallest_gap_in_mechanism = gap.loc["1990-10-08":"1992-09-16"].min()

# the cuts of the British rate while the pound was in the mechanism
british_rate = policy_rates["United Kingdom"].loc["1990-10-05":"1992-09-16"]
cuts = british_rate[british_rate.diff() < 0]
```
{% endcapture %}
{% include ft-chart.html id="bw-rates" src="/assets/data/article-charts.json" label="Policy rates of the Bank of England and the Bundesbank, daily from 1989 to 1993, and the gap between them" code=code_rates mcp="What was the central bank policy rate of the United Kingdom and of Germany in the daily BIS data from 2 January 1989 to 31 December 1993, on which days did the British rate change, and what was the British rate minus the German rate on 5 October 1990 and on 15 September 1992?" %}

**British interest rates came down towards German ones while German rates were going up.**

When the pound joined, the British rate was almost seven percentage points above the German one. That left plenty of room, and the Bank of England cut nine times in the year and a half that followed. Germany went the other way. Reunification in 1990 had brought a building boom and a large budget deficit, and the Bundesbank raised its rate to keep prices in check. By the summer of 1992 the British rate was barely above the German one. From then on the British rate could only follow the German one, which was rising.

## A Recession at German Interest Rates

For prices, membership did what it was meant to do. Inflation in Britain more than halved in the two years after the pound joined. But when inflation falls and the interest rate can't follow, borrowing gets more expensive after inflation. The economy this happened to was already weak:

{% capture code_squeeze %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1988-01-01", end_date="1992-12-31")

# the policy rate at the end of each month
policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
policy_rate = policy_rates["United Kingdom"].ffill()
policy_rate = policy_rate.groupby(policy_rate.index.str[:7]).last()

# consumer price inflation as the change of the OECD index on a year earlier
index = economics.get_consumer_price_index(countries="United Kingdom", period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index["United Kingdom"].pct_change(12)

data = pd.DataFrame({"Policy rate": policy_rate, "Inflation": inflation}).loc["1989-01":"1992-09"]
data["Real policy rate"] = data["Policy rate"] - data["Inflation"]

unemployment = economics.get_unemployment_rate(countries="United Kingdom", period="monthly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment["United Kingdom"].loc["1989-01":"1992-09"]

# growth, mortgage rates and house prices by year in the Bank of England's dataset
millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)
growth = millennium["Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders (growth rate)"].loc["1989":"1992"]
mortgage_rates = millennium["Mortgage rates"].loc["1989":"1992"]
house_prices = millennium["House price index"].loc["1992"] / millennium["House price index"].loc["1989"] - 1

# total reserves at the end of each year, in millions of dollars
reserves = economics.get_foreign_exchange_reserves(countries="United Kingdom")
reserves.index = reserves.index.astype(str)
reserves = reserves["United Kingdom"].loc["1991":"1992"]

# Sweden: the marginal rate of the Riksbank, and the krona in D-marks on its first day of floating
swedish_rate = policy_rates["Sweden"].loc["1992-09-08":"1992-09-22"]
rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)
krona = (rates["Germany"] / rates["Sweden"]).dropna()
krona_on_20_november = krona.loc["1992-11-20"] / krona.loc["1992-11-19"] - 1
```
{% endcapture %}
{% include ft-chart.html id="bw-squeeze" src="/assets/data/article-charts.json" label="Policy rate, consumer price inflation, the policy rate after inflation and unemployment in the United Kingdom, monthly from January 1989 to September 1992" code=code_squeeze mcp="What was the central bank policy rate of the United Kingdom at the end of each month from January 1989 to September 1992 in the daily BIS data, what was the change on a year earlier of the OECD monthly consumer price index of the United Kingdom in those months, and what was the monthly unemployment rate of the United Kingdom?" %}

**By the summer of 1992 money cost more after inflation than it had when Britain joined, in an economy that was barely growing.**

After inflation the policy rate, the rate set by the Bank of England, was above 6% in August 1992. Output fell in 1991 and hardly grew in 1992, and unemployment climbed towards one in ten of the labour force. Most British mortgages had a floating rate, so every month that rates stayed up came straight out of household budgets, and house prices were falling. A government that wanted lower rates for its own voters could only wait for the Bundesbank, which had its own problems to deal with.

## The Market Stopped Believing

In the summer of 1992 the doubts spread to the whole arrangement. Danish voters rejected the Maastricht treaty in June, which put the plan for a single European currency in question, and France was to hold its own vote on 20 September. According to the Bank of England's later account, the market expected new central rates right after the French vote. That made it cheap to sell the weaker currencies for a few weeks and wait.[^boe] Italy devalued the lira on the weekend before Black Wednesday, and the small cut the Bundesbank made on the Monday was "smaller than some market participants had expected".[^boe] The selling turned to the pound, which had been close to its floor since late August:

{% capture code_pound %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="2025-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the BIS quotes each currency per dollar, and the currencies that joined the euro in euros
# at their fixed conversion rates: 1.95583 D-marks, 6.55957 francs, 1936.27 lire, 166.386 pesetas
# (from 1999 the D-mark series is the euro times 1.95583)
marks_per_dollar = rates["Germany"] * 1.95583
pound = (marks_per_dollar / rates["United Kingdom"]).dropna()
franc = (marks_per_dollar / (rates["France"] * 6.55957)).dropna()
lira = (marks_per_dollar / (rates["Italy"] * 1936.27)).dropna()
peseta = (marks_per_dollar / (rates["Spain"] * 166.386)).dropna()

# the first tab: daily to the end of 1993
pound_to_1993 = pound.loc[:"1993-12-31"]

# the second tab: at the end of each month to December 2025, against the old central rate of 2.95
pound_to_2025 = pound.groupby(pound.index.str[:7]).last()
december_2025 = pound_to_2025.loc["2025-12"]
below_central_rate = december_2025 / 2.95 - 1
first_month_back_above = pound_to_2025.loc["1992-10":][pound_to_2025.loc["1992-10":] >= 2.95].index[0]

# the 493 trading days in the mechanism, against the lower limit of 2.7780
in_mechanism = pound.loc["1990-10-08":"1992-09-16"]
days_below_2_80 = (in_mechanism < 2.80).sum()

# the first day outside and the lowest rate afterwards
fall_on_17_september = pound.loc["1992-09-17"] / pound.loc["1992-09-16"] - 1
afterwards = pound.loc["1992-09-16":"1993-12-31"]
lowest_day = afterwards.idxmin()
fall_to_lowest_day = afterwards.min() / pound.loc["1992-09-16"] - 1

# four currencies in D-marks with 11 September 1992 = 100
currencies = pd.DataFrame({"Pound": pound, "Lira": lira, "Peseta": peseta, "French franc": franc})
currencies = currencies.loc["1992-07-01":"1992-12-31"].dropna()
currencies = currencies / currencies.loc["1992-09-11"] * 100
```
{% endcapture %}
{% include ft-chart.html id="bw-pound" src="/assets/data/article-charts.json" label="D-marks per pound, daily from 1990 to 1993 with the central rate and the lower limit of the Exchange Rate Mechanism, and at the end of each month from 1990 to 2025" code=code_pound mcp="What was the daily BIS exchange rate of the United Kingdom, Germany, France, Italy and Spain against the US dollar from 1 July 1992 to 31 December 1993, by how much did the pound change against the D-mark between 16 September 1992 and 24 February 1993, and what was the pound worth in D-marks on 31 December 2025, with the euro at 1.95583 D-marks?" %}

**Once it was let go, the pound lost about a sixth of its value against the D-mark in five months.**

The government had already announced that it would borrow billions in foreign currency to support the pound, and on the Wednesday the Bank's account speaks of "massive intervention".[^boe] The other defence was the interest rate, and the market did not believe in it. Few in the money market thought a large rise likely, the Bank wrote, "because it would have been so contrary to domestic needs as to be unsustainable".[^boe] A country that had not yet recovered from a recession was not going to live with rates of 15%, so the rises did not lift the pound from its floor, and the next morning the rate was back where it had started.

Britain was not alone. The lira left the mechanism the next day and Spain devalued the peseta. Sweden, which was defending its own peg that week, raised its overnight rate to 500% and let the krona go two months later. The French franc came under attack as well, but held.

The fall did not last. By the summer of 1997 the pound was back at its old central rate, and in the first years of the euro, which replaced the D-mark in 1999, it was worth more than that. It lost ground in the financial crisis of 2008 and again after the referendum of 2016, in which Britain voted to leave the European Union. In December 2025 a pound bought 1.15 euros, which at the conversion rate of 1999 is 2.24 D-marks, about a quarter below the rate Britain had tried to defend.

## Cheaper Money Without the Feared Inflation

With no exchange rate to defend, interest rates could be set for Britain alone, and the Bank of England cut quickly over the winter:

{% capture code_after %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1987-01-01", end_date="1996-12-31")

policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
policy_rate = policy_rates["United Kingdom"].ffill()
changes = policy_rate.loc["1992-09-01":"1993-12-31"][policy_rate.loc["1992-09-01":"1993-12-31"].diff() != 0]
policy_rate = policy_rate.groupby(policy_rate.index.str[:7]).last()

index = economics.get_consumer_price_index(countries="United Kingdom", period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation = index["United Kingdom"].pct_change(12)

data = pd.DataFrame({"Policy rate": policy_rate, "Inflation": inflation}).loc["1992-01":"1996-12"]
highest_inflation_after_exit = data["Inflation"].loc["1992-09":].max()
lowest_inflation_after_exit = data["Inflation"].loc["1992-09":].min()
real_rate_1993_to_1996 = (data["Policy rate"] - data["Inflation"]).loc["1993-01":"1996-12"].mean()

millennium = economics.get_millennium_of_macroeconomic_data()
millennium.index = millennium.index.astype(str)
growth = millennium["Real UK GDP at market prices, geographically-consistent estimate based on post-1922 borders (growth rate)"].loc["1988":"1996"]

unemployment = economics.get_unemployment_rate(countries="United Kingdom", period="monthly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment["United Kingdom"].loc["1992-01":"1996-12"]
```
{% endcapture %}
{% include ft-chart.html id="bw-after" src="/assets/data/article-charts.json" label="Policy rate and consumer price inflation, real GDP growth and unemployment in the United Kingdom, 1992 to 1996" code=code_after mcp="On which days did the central bank policy rate of the United Kingdom change between September 1992 and December 1993 in the daily BIS data, what was the change on a year earlier of the OECD monthly consumer price index of the United Kingdom from January 1992 to December 1996, and what was real GDP growth of the United Kingdom in each year from 1988 to 1996 in the Bank of England's millennium of macroeconomic data?" %}

**About four months later the policy rate was four percentage points lower, and inflation did not come back.**

A cheaper pound makes imported goods dearer, and the usual expectation after such a fall is a burst of inflation. In the four years that followed, inflation never rose above where it had been in September 1992. The economy grew again from 1993, and unemployment, which peaked early that year, came down steadily. My reading is that the slack in the economy explains the missing inflation. With so many people out of work, shops and employers could not pass on dearer imports. The data shows the order of events and can't prove the cause.

## Then and Now: France Kept Its Peg and Paid in Jobs

Ten months later the same market turned on the French franc, and France chose the other way out. After heavy selling in July 1993 the finance ministers and central bank governors of the member countries widened the bands of the mechanism to 15% either side from August and left the central rates as they were.[^emi] The franc could now fall almost as far as the pound had without breaking a rule. It hardly used that room:

{% capture code_franc %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1992-01-01", end_date="1994-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# D-marks per pound and per franc, from the BIS rates per dollar
marks_per_dollar = rates["Germany"] * 1.95583
pound = (marks_per_dollar / rates["United Kingdom"]).dropna()
franc = (marks_per_dollar / (rates["France"] * 6.55957)).dropna()


def around(series, day, before=60, after=360):
    """From 60 trading days before a day to 360 after it, with that day at 100."""
    labels = list(series.index)
    position = labels.index(day)
    path = series.iloc[position - before : position + after + 1] / series.loc[day] * 100
    return pd.Series(path.to_numpy(), index=range(-before, after + 1))


paths = pd.DataFrame(
    {
        "Pound from 16 September 1992": around(pound, "1992-09-16"),
        "Franc from 30 July 1993": around(franc, "1993-07-30"),
    }
)
largest_fall = paths.min() / 100 - 1
franc_after_30_july = franc.loc["1993-08-03":]
franc_back = franc_after_30_july[franc_after_30_july >= franc.loc["1993-07-30"]].index[0]

policy_rates = economics.get_central_bank_policy_rate(period="daily")
policy_rates.index = policy_rates.index.astype(str)
policy_rates = policy_rates[["France", "Germany", "United Kingdom"]].ffill().loc["1992-01-02":"1994-12-30"]

unemployment = economics.get_unemployment_rate(countries=["France", "United Kingdom"], period="monthly")
unemployment.index = unemployment.index.astype(str)
unemployment = unemployment.loc["1992-01":"1994-12"]

# consumer price inflation in France and Germany in July 1993
index = economics.get_consumer_price_index(countries=["France", "Germany"], period="monthly", oecd_source=True)
index.index = index.index.astype(str)
inflation_july_1993 = index.pct_change(12).loc["1993-07"]

# the central rate of the franc, from the two conversion rates into the euro
francs_per_mark = 6.55957 / 1.95583
```
{% endcapture %}
{% include ft-chart.html id="bw-franc" src="/assets/data/article-charts.json" label="The pound in D-marks around 16 September 1992 and the French franc in D-marks around 30 July 1993, with policy rates and unemployment rates from 1992 to 1994" code=code_franc mcp="What was the daily BIS exchange rate of France and of Germany against the US dollar from 5 May 1993 to 30 December 1994, by how much did the French franc change against the D-mark between 30 July 1993 and 16 August 1993, what was the central bank policy rate of France and Germany on those days, and what was the monthly unemployment rate of France and the United Kingdom from January 1992 to December 1994?" %}

**France let the franc slip only a little and brought it back, and its unemployment stayed high.**

The franc was back at its old level by December. The Banque de France kept its rate close to Germany's and came down only as fast as the Bundesbank did. In the summer of 1993 about one in ten people in the labour force were out of work in both countries. By the end of 1994 unemployment had fallen in Britain, whose rates had dropped below Germany's soon after its exit, but not in France. France did get what it held on for. Its inflation was lower than Germany's, and in 1999 the franc went into the euro at the central rate it had defended.

What I take from the two episodes is that the pressure on a pegged currency is best read from the country's own economy. The series to watch are the policy rate after inflation and the unemployment rate, next to the interest rate of the country it is pegged to. When the rate after inflation rises together with unemployment, holding the peg gets expensive, and the market can make that sum as well as the government, as [Mexico found with its peso in December 1994](/articles/tequila-crisis-1994). France shows the limit of that reading: its government accepted the cost and kept the central rate.

[^boe]: [Bank of England, Operation of monetary policy, Quarterly Bulletin, November 1992](https://www.bankofengland.co.uk/quarterly-bulletin/1992/q4/operation-of-monetary-policy){:target="_blank"}
[^emi]: [European Monetary Institute, Annual Report 1994](https://www.ecb.europa.eu/pub/pdf/annrep/ar1994en.pdf){:target="_blank"}

### Data and method

**Source:** the daily US dollar exchange rates and central bank policy rates of the [Bank for International Settlements](https://data.bis.org/){:target="_blank"}, 1989 to 1994, and the exchange rates up to 31 December 2025 for the second tab of the chart of the pound in D-marks; the OECD's monthly consumer price index and monthly unemployment rates, 1988 to 1996; the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for yearly growth, mortgage rates and house prices, 1988 to 1996; and the World Bank's total reserves, which come from the IMF's International Financial Statistics, for the end of 1991 and 1992.

**How the series is built:** the exchange rate is one quote per trading day against the dollar, and the currencies that later joined the euro are given in euros at their fixed conversion rates. From 1999 the D-mark no longer existed, so the pound in D-marks is its euro rate times 1.95583, taken at the end of each month in the second tab of that chart. The British policy rate is the rate at which the Bank of England dealt with the money market, 0.12 percentage points below the base rate of the banks, so 9.88% stands for the 10% of the newspapers. The German rate is the Bundesbank's rate on its repurchase operations, and the French one the lower of the Banque de France's two official rates. Unemployment follows the survey definition, seasonally adjusted.

**What I did to it:** I converted the German, French, Italian and Spanish series back to D-marks, francs, lire and pesetas (1.95583, 6.55957, 1936.27 and 166.386 per euro) and divided D-marks per dollar by each currency per dollar to get its price in D-marks. Inflation is the change of the consumer price index on the same month a year earlier, and the real policy rate is the policy rate at the end of the month minus that inflation. For the comparison with France each line is the currency divided by its quote on the last day of the old arrangement, 16 September 1992 for the pound and 30 July 1993 for the franc. Reserves are converted from millions of dollars.

**Limits:** the rates of 12% and 15% of 16 September 1992 are not in the policy rate series, because neither lasted long enough to become the Bank's dealing rate. They, the times of the announcements, the lower limit of 2.7780 D-marks, the devaluations of the lira and the peseta and the borrowing of ECU 10 billion come from the Bank of England's Quarterly Bulletin of November 1992. One quote a day hides how the pound traded within 16 September. Reserves at the end of a year include borrowed money and say little about what was spent on one day. The real rate uses inflation over the past year, where a borrower cares about the next one.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Bank of England, "[Operation of monetary policy](https://www.bankofengland.co.uk/quarterly-bulletin/1992/q4/operation-of-monetary-policy){:target="_blank"}" (Quarterly Bulletin, November 1992), the Bank's own account of July to September 1992, hour by hour for 16 September. Barry Eichengreen and Charles Wyplosz, "[The Unstable EMS](https://www.brookings.edu/articles/the-unstable-ems/){:target="_blank"}" (Brookings Papers on Economic Activity, 1993, no. 1), on why the mechanism came under attack in 1992 and whether the attacks fulfilled themselves. European Monetary Institute, "[Annual Report 1994](https://www.ecb.europa.eu/pub/pdf/annrep/ar1994en.pdf){:target="_blank"}" (1995), for the realignments of 1992 and 1993 and the widening of the bands.

{% include ft-charts-script.html %}
