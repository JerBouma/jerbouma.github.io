---
title: "Black Wednesday 1992: Why the Pound Left the ERM"
seo_title: "Black Wednesday 1992 Explained: The Pound Leaves the ERM"
date: 2030-06-04 15:00:00 +0200
last_modified_at: 2030-06-04
permalink: /articles/black-wednesday-1992
excerpt: "On 16 September 1992 the Bank of England announced interest rates of 12% and then 15% on the same day, and the pound left the Exchange Rate Mechanism the same evening. Five months later it stood 16.0% lower against the D-mark."
description: "Black Wednesday 1992 explained with data: two rate rises in one day, a pound that fell 16.0% against the D-mark after leaving the ERM, and why the peg could not hold."
layout: single
classes: wide-sidebar article-document
author_profile: false
collection: article
tags: [Macroeconomics, History]
share: true
series: history
standfirst: "A government promised to hold the pound at 2.95 D-marks and gave up in a single day. Interest rates had to follow Germany's upwards while the British economy needed them lower."
key_points:
  - "On 16 September 1992 a rate of 12% was announced at 11.00 am and one of 15% later that day. The pound left the Exchange Rate Mechanism that evening and stood 16.0% lower against the D-mark on 24 February 1993."
  - "The gap between the British and the German policy rate went from 6.88 percentage points on 5 October 1990 to 0.18 in July 1992. The policy rate after inflation rose to 6.2% in August 1992, with unemployment at 9.9%."
  - "Outside the mechanism the policy rate fell from 9.88% to 5.88% in four months. Inflation was 3.7% in September 1992 and did not pass that level in any month to December 1996."
cover:
  image: /assets/images/articles/black-wednesday-1992/cover.jpg
  alt: "Colour photograph of Threadneedle Street in the City of London in July 1993, with the Bank of England on the left, the portico of the Royal Exchange on the right, a double-decker bus and office towers behind."
  credit: "Threadneedle Street outside the Royal Exchange and the Bank of England, London, 17 July 1993, photo by Martin Wheatley, CC BY-SA 4.0 (Wikimedia Commons, cropped)"
  link: "https://commons.wikimedia.org/wiki/File:Threadneedle_Street,_London_outside_Royal_Exchange_looking_towards_Tower_42,_July_1993.jpg"
  position: "50% 55%"
  creator: "Martin Wheatley"
  license: "https://creativecommons.org/licenses/by-sa/4.0/"
---

At 11.00 am on Wednesday 16 September 1992 the Bank of England announced that its lending rate was 12%, up from 10%. Later that day a second rise was announced, to 15%. Just after 7.30 pm the Chancellor of the Exchequer, Norman Lamont, said that the pound was leaving the Exchange Rate Mechanism of the European Monetary System, and the 15% was withdrawn before it took effect.

Why could the United Kingdom not hold the pound at its rate of 2.95 D-marks? To stay in the mechanism its interest rates could not fall below Germany's, and Germany was raising rates after its reunification while Britain was in a recession. After two years the British rate stood 0.18 percentage points above the German one, with unemployment near 10%. A fixed exchange rate holds as long as people believe that the central bank will pay what it costs to keep it, and a rate of 15% in that economy was a price nobody believed would be paid for long. The pound stood 16.0% lower against the D-mark five months later. I follow the episode from 1989 to 1996 with the daily exchange rates and policy rates of the Bank for International Settlements, the OECD's monthly consumer prices and unemployment rates and the Bank of England's millennium dataset.

## The Pound Fell 16% in Five Months

The pound joined the mechanism on 8 October 1990 with a central rate of 2.95 D-marks. Most members kept their currencies within 2.25% of their central rates and the pound had the wide band, which put its lower limit against the D-mark at 2.7780, 5.8% below the central rate. At that limit the Bank of England had to buy every pound that was offered. D-marks per pound from 1990 to 1993, with the months around the exit in the second tab and three other currencies in the third:

{% capture code_pound %}
```python
# pip install financetoolkit
import pandas as pd
from financetoolkit import Economics

economics = Economics(start_date="1990-01-01", end_date="1993-12-31")

rates = economics.get_exchange_rates(period="daily")
rates.index = rates.index.astype(str)

# the BIS quotes each currency per dollar, and the currencies that joined the euro in euros
# at their fixed conversion rates: 1.95583 D-marks, 6.55957 francs, 1936.27 lire, 166.386 pesetas
marks_per_dollar = rates["Germany"] * 1.95583
pound = (marks_per_dollar / rates["United Kingdom"]).dropna()
franc = (marks_per_dollar / (rates["France"] * 6.55957)).dropna()
lira = (marks_per_dollar / (rates["Italy"] * 1936.27)).dropna()
peseta = (marks_per_dollar / (rates["Spain"] * 166.386)).dropna()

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
{% include ft-chart.html id="bw-pound" src="/assets/data/article-charts.json" label="D-marks per pound, daily from 1990 to 1993, with the central rate and the lower limit of the Exchange Rate Mechanism" code=code_pound mcp="What was the daily BIS exchange rate of the United Kingdom, Germany, France, Italy and Spain against the US dollar from 1 July 1992 to 31 December 1993, and by how much did the pound change against the D-mark between 16 September 1992 and 24 February 1993?" %}

**The pound was at 2.7781 D-marks on 16 September 1992, on its lower limit, and at 2.3335 on 24 February 1993, which is 16.0% lower.** The first day outside the mechanism took 4.9% off, the largest one-day fall of the pound against the D-mark between 1990 and 1993. Against the central rate of 2.95 the fall to February 1993 comes to 20.9%.

For most of its 493 trading days in the mechanism the pound was nowhere near the limit. The average was 2.91 D-marks, and the 15 days below 2.80 all came from 25 August 1992. The summer is where it turned. Danish voters rejected the Maastricht treaty on 2 June, which put the plan for a single currency in doubt, and France was to vote on 20 September. The Bank of England's [account of these months](https://www.bankofengland.co.uk/quarterly-bulletin/1992/q4/operation-of-monetary-policy){:target="_blank"} describes a market that had come to expect new central rates right after the French vote, which made it cheap to sell the weak currencies for a few weeks and wait.

The pound was one of several. The lira was devalued by 7% on the weekend of 12 and 13 September and left the mechanism together with the pound, and the peseta was devalued by 5%. At the end of 1992 the lira stood 16.3% below its D-mark rate of 11 September, the pound 12.1% and the peseta 8.4%. The French franc, which was sold as well, was within 0.2% of where it had been.

## The Gap With German Rates Shrank to 0.18 Points

A fixed exchange rate ties two interest rates together. If the pound cannot fall against the D-mark, an investor has no reason to hold pounds at a lower rate than D-marks, so the British rate cannot go below the German one for long. The policy rates of the two central banks, with the gap between them in the second tab:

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

**On 5 October 1990, the last day before entry, the British policy rate was 14.88% and the German one 8.00%, a gap of 6.88 percentage points. In July 1992 the gap was 0.18.** The Bank of England cut its rate nine times from the day of entry, to 9.88% on 5 May 1992. The Bundesbank went the other way. Reunification in 1990 had brought a boom and a budget deficit in Germany, and its rate rose from 8.00% to 9.70% on 22 July 1992.

The cut of May 1992 was the last one there was room for. From then on the British rate could only follow the German one, and the German one was rising. The Bundesbank did lower its official rates on 14 September, the Lombard rate by 25 basis points and the discount rate by 50, but the Bank's account calls that "smaller than some market participants had expected".

## A Real Rate of 6.2% With Unemployment Near 10%

What 9.88% meant for the British economy depends on inflation, which fell faster than the interest rate. The policy rate and consumer price inflation, with the difference between them in the second tab and unemployment in the third:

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

**The policy rate minus inflation was 4.6% in October 1990 and 6.2% in August 1992, although the rate itself had come down by four percentage points in between.** This is the decomposition of the squeeze. Inflation fell from 9.2% in October 1990 to 3.7% in August 1992, which was what membership had been meant to achieve. But every point that inflation fell without a cut in the rate made borrowing dearer in real terms, and after May 1992 there were no cuts.

The economy it fell on was weak. Output shrank 1.1% in 1991 and grew 0.4% in 1992, and unemployment went from 7.3% of the labour force in October 1990 to 9.9% in August 1992. Most British mortgages had a floating rate. The average mortgage rate was 15.0% in 1990 and 10.3% in 1992, and house prices were 5.9% lower in 1992 than in 1989.

That is why the rates of 16 September did not work. A rate rise defends a currency when the market believes it can be kept up, and the Bank's own account says that few in the money market thought a large rise likely, "because it would have been so contrary to domestic needs as to be unsustainable". The 12% of 11.00 am did not lift the pound from its floor, and neither did the 15%. At 9.30 the next morning the rate was 10% again. Sweden, which was defending its own peg that week, put its marginal rate at 500%, and the krona lost 10.6% against the D-mark on 20 November, after it was allowed to float.

The reserves show the other side of the day. The government had announced on 3 September that it would borrow ECU 10 billion in foreign currency to support the pound, and the Bank's account speaks of "massive intervention" on the 16th. The total reserves of the United Kingdom were $48.6 billion at the end of 1991 and $42.8 billion at the end of 1992, a figure that includes what was borrowed.

## Outside the Mechanism the Rate Fell Four Points in Four Months

With the exchange rate gone, the interest rate could be set for the British economy. The policy rate and inflation from 1992 to 1996, with growth in the second tab and unemployment in the third:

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

**The policy rate was 9.88% on 21 September 1992 and 5.88% on 26 January 1993, four cuts of one percentage point in four months.** A pound that buys 16% fewer D-marks makes imports dearer, and the usual expectation after such a fall is higher inflation, which did not come. Inflation was 3.7% in September 1992, did not pass that level in any month to December 1996 and was at its lowest in October 1994, at 1.7%.

Output grew 2.5% in 1993 and 3.9% in 1994. Unemployment was at its highest in January 1993, at 10.7%, and stood at 7.7% in December 1996. My reading is that the slack in the economy explains the missing inflation: with one in ten of the labour force out of work, shops and employers could not pass on dearer imports. The data shows the sequence and cannot prove the cause.

## Then and Now: France Kept Its Peg in 1993 and Paid in Jobs

Ten months later the same market turned on the French franc, and France chose the other way out. After heavy selling in July 1993 the ministers and central bank governors of the member countries widened the bands of the mechanism to 15% on either side from 2 August 1993 and left the central rates as they were, as the European Monetary Institute's [annual report for 1994](https://www.ecb.europa.eu/pub/pdf/annrep/ar1994en.pdf){:target="_blank"} records. From then on the franc could fall almost as far as the pound had without breaking a rule. The pound and the franc around their two dates, with the policy rates in the second tab and unemployment in the third:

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

**The franc lost 3.3% against the D-mark between 30 July and 16 August 1993 and was back at its level of 30 July on 9 December, where the pound had lost 16.0%.** France had room for a fall more than four times as large and did not use it. Its policy rate stayed just under the German one in those months, 6.75% against 6.95% on 30 July, and came down only as fast as the Bundesbank's did.

The cost shows in the third tab. Unemployment was 10.3% in both countries in July 1993. In December 1994 it was 10.4% in France and 8.9% in the United Kingdom, whose policy rate had been below the German one since 22 September 1992.

France did get what it held on for. Its inflation was 2.1% in July 1993, lower than Germany's, so its prices were not drifting away from German ones at the fixed rate. The franc went into the euro in 1999 at about 3.354 francs per D-mark, the central rate it had defended.

What I take from the two episodes is that the pressure on a pegged currency is best read from the country's own economy. The series to watch are the policy rate after inflation and the unemployment rate, next to the rate of the country it is pegged to. A real rate that rises while unemployment does tells you what holding the peg costs, and the market makes the same sum, as [Mexico found with its peso in December 1994](/articles/tequila-crisis-1994). France shows the limit of that reading. With unemployment at 10.3% and a policy rate well above its inflation, its government accepted the cost and kept the central rate.


### Data and method

**Source:** the daily US dollar exchange rates and central bank policy rates of the [Bank for International Settlements](https://data.bis.org/){:target="_blank"}, 1989 to 1994; the OECD's monthly consumer price index and monthly unemployment rates, 1988 to 1996; the Bank of England's "[A millennium of macroeconomic data](https://www.bankofengland.co.uk/statistics/research-datasets){:target="_blank"}" (version 3.1) for yearly growth, mortgage rates and house prices, 1988 to 1996; and the World Bank's total reserves, which come from the IMF's International Financial Statistics, for the end of 1991 and 1992.

**How the series is built:** the exchange rate is one quote per trading day against the dollar, and the currencies that later joined the euro are given in euros at their fixed conversion rates. The British policy rate is the rate at which the Bank of England dealt with the money market, 0.12 percentage points below the base rate of the banks, so 9.88% stands for the 10% of the newspapers. The German rate is the Bundesbank's rate on its repurchase operations, and the French one the lower of the Banque de France's two official rates. Unemployment follows the survey definition, seasonally adjusted.

**What I did to it:** I converted the German, French, Italian and Spanish series back to D-marks, francs, lire and pesetas (1.95583, 6.55957, 1936.27 and 166.386 per euro) and divided D-marks per dollar by each currency per dollar to get its price in D-marks. Inflation is the change of the consumer price index on the same month a year earlier, and the real policy rate is the policy rate at the end of the month minus that inflation. For the comparison with France each line is the currency divided by its quote on the last day of the old arrangement, 16 September 1992 for the pound and 30 July 1993 for the franc. Reserves are converted from millions of dollars.

**Limits:** the rates of 12% and 15% of 16 September 1992 are not in the policy rate series, because neither lasted long enough to become the Bank's dealing rate. They, the times of the announcements, the lower limit of 2.7780 D-marks, the devaluations of the lira and the peseta and the borrowing of ECU 10 billion come from the Bank of England's Quarterly Bulletin of November 1992. One quote a day hides how the pound traded within 16 September. Reserves at the end of a year include borrowed money and say little about what was spent on one day. The real rate uses inflation over the past year, where a borrower cares about the next one.

**Reproduce it:** the charts are made with the [Finance Toolkit](/projects/financetoolkit), my open-source Python library, which reads all of these datasets directly ([Economics docs](/projects/financetoolkit/docs/economics)). The Python button on each chart shows the code and the MCP button a question that returns the same data.

**Further reading:** Bank of England, "[Operation of monetary policy](https://www.bankofengland.co.uk/quarterly-bulletin/1992/q4/operation-of-monetary-policy){:target="_blank"}" (Quarterly Bulletin, November 1992), the Bank's own account of July to September 1992, hour by hour for 16 September. Barry Eichengreen and Charles Wyplosz, "[The Unstable EMS](https://www.brookings.edu/articles/the-unstable-ems/){:target="_blank"}" (Brookings Papers on Economic Activity, 1993, no. 1), on why the mechanism came under attack in 1992 and whether the attacks fulfilled themselves. European Monetary Institute, "[Annual Report 1994](https://www.ecb.europa.eu/pub/pdf/annrep/ar1994en.pdf){:target="_blank"}" (1995), for the realignments of 1992 and 1993 and the widening of the bands.

{% include ft-charts-script.html %}
